"""Optional comparative backend for the actual embedded workbench.
Requires Python 3, Node.js and CoolProp. Model-to-model comparison only."""
import json
import pathlib
import subprocess
import sys

try:
    import CoolProp
    from CoolProp.CoolProp import PropsSI
except ImportError:
    print("NOT RUN: optional CoolProp is not installed")
    sys.exit(2)

html=pathlib.Path(__file__).resolve().parents[1]/"thermopipe_thermal_workbench.html"
js=r"""
import fs from 'node:fs';
import vm from 'node:vm';
const html=fs.readFileSync(process.argv[1],'utf8');
const ctx=vm.createContext({});
vm.runInContext(html.match(/<script id="model">([\s\S]*?)<\/script>/)[1],ctx);
console.log(JSON.stringify([20,25,30,40,45,50,60,65,70,80,85,90,100].map(t=>ctx.ThermoCore.properties(t))));
"""
rows=json.loads(subprocess.check_output(["node","--input-type=module","-e",js,str(html)],text=True))
failures=[]
for row in rows:
    T=row["temperatureK"]
    val=lambda prop,q: PropsSI(prop,"T",T,"Q",q,"Water")
    ref={"pressure":val("P",0),"rhoL":val("D",0),"rhoV":val("D",1),
         "hfg":val("H",1)-val("H",0),"muL":val("V",0),"muV":val("V",1),
         "kL":val("L",0),"kV":val("L",1),"cpL":val("C",0),"cpV":val("C",1),
         "sigma":val("surface_tension",0)}
    errors={k:(row[k]-v)/v for k,v in ref.items()}
    print(json.dumps({"temperature_C":row["temperatureC"],"backend":CoolProp.__version__,"candidate_relative_discrepancies":errors}))
    failures.extend((row["temperatureC"],k,v) for k,v in errors.items() if abs(v)>0.015)
print(json.dumps({"screening_tolerance_relative":0.015,"failures":failures,"qualification":"computational comparison only"}))
sys.exit(bool(failures))

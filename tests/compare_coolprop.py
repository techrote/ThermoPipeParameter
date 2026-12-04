"""Optional comparison with installed CoolProp. No dependency needed for offline HTML.
Run: python tests/compare_coolprop.py
Print discrepancies; not a claim of independent experimental validation."""
import json, pathlib, re, sys
try:
    import CoolProp
    from CoolProp.CoolProp import PropsSI
except ImportError:
    print("NOT RUN: optional CoolProp is not installed")
    sys.exit(2)
html=(pathlib.Path(__file__).resolve().parents[1]/"thermopipe_thermal_workbench.html").read_text()
rows=json.loads(re.search(r"const data=(\[[\s\S]*?\]);",html).group(1).replace(" ", "").replace("\n","").replace(",.",",0.").replace("[.","[0."))
# Source rows are original published units; compare with SI outputs.
for t,p,rl,rv,h,ml,mv,kl,kv,cpl,cpv in rows:
    T=t+273.15
    ref={"p":p*1e6,"rhoL":rl,"rhoV":rv,"hfg":h*1000,"muL":ml*1e-6,"muV":mv*1e-6,"kL":kl*.001,"kV":kv*.001,"cpL":cpl*1000,"cpV":cpv*1000}
    val=lambda prop,q: PropsSI(prop,"T",T,"Q",q,"Water")
    cp={"p":val("P",0),"rhoL":val("D",0),"rhoV":val("D",1),"hfg":val("H",1)-val("H",0),"muL":val("V",0),"muV":val("V",1),"kL":val("L",0),"kV":val("L",1),"cpL":val("C",0),"cpV":val("C",1)}
    print(json.dumps({"temperature_C":t,"backend":CoolProp.__version__,"relative_discrepancies":{k:(cp[k]-ref[k])/ref[k] for k in ref}}))

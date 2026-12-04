# Thermal modelling workbench 002.1 — Draft/HOLD

## Scope and launch

Open `thermopipe_thermal_workbench.html` directly in a browser; no network assets or package installation. This is an educational scientific successor, not a pressure-vessel calculator. The original `thermopipe_parameter_suite.html` is byte-preserved at blob `16487349961881c888b4fb3cd0440ffbaeffe1fb`, base commit `290c47080f5500ce6d8dcf252754acc64547308f`. Its historical volatile-fluid recommendations are **not endorsed and not part of the successor**. No fabrication, charging, operation, heating, or pressurization instructions are provided. No mainline merge is requested.

## Source and equation ledger

* NISTIR 5078, Table 1, printed pages 4–5: [saturation temperature table](https://www.nist.gov/system/files/documents/srd/NISTIR5078-Tab1.pdf). Nine water temperature knots, 20–100 °C. Pressure in MPa converted to Pa, liquid/vapour density in kg/m³, latent heat in kJ/kg converted to J/kg. Four disjoint withheld rows (25,45,65,85 °C) for numerical interpolation checking.
* ASHRAE Handbook Fundamentals 2025, Chapter 1, Tables 3 (specific heat) and 6 (transport): [reference](https://handbook.ashrae.org/Handbooks/F25/SI/f25_ch01/f25_ch01_si.aspx). Nine corresponding water saturation knots; viscosity µPa s to Pa s, conductivity mW/(m K) to W/(m K), cp kJ/(kg K) to J/(kg K). These tables use IAPWS-based formulations; NIST and ASHRAE are not independent experimental datasets. Property data are rounded reference calculations, not new measurements.
* IAPWS R1-76(2014): [surface tension](https://iapws.org/technical-guidance/release/Surf-H2O); sigma = 0.2358 tau^1.256 (1 - 0.625 tau) N/m, tau=1-T/647.096, T in kelvin. Workbench restricts this to its common 20–100 °C property domain.
* [CoolProp water references](https://coolprop.org/fluid_properties/fluids/Water.html): optional comparison script only. No bundled library. The comparison is not physical validation and has not been executed in the authoring environment.
* Linear interpolation for densities of liquid, enthalpy difference, conductivities, cp. Log-linear for pressure, vapour density, viscosities. Endpoint exact; no extrapolation. Derivatives may change at knots. Sampled discrepancies are not globally certified bounds; uncertainty of correlations and reference data is unquantified.

| Property | Maximum absolute relative difference at four withheld points |
|---|---:|
| pressure | 0.56517% |
| rhoL | 0.01153% |
| rhoV | 0.55089% |
| hfg | 0.00218% |
| muL | 0.42168% |
| muV | 0.03154% |
| kL | 0.05771% |
| kV | 0.05426% |
| cpL | 0.01196% |
| cpV | 0.03455% |

### Abstract models

Series resistances R = Rh + Ra + Rc in K/W; conductance G = 1/R in W/K; Q = G deltaT in W. Boundary and axial resistance are prescribed abstract parameters, not calculated from real devices. Alternative response Q/(1+abs(deltaT)/scale) is an explicitly illustrative nonlinear model; not fitted or validated. Signed ideal latent flow Q/hfg and equal opposite return mass accounting use water only; no capillary or hydrodynamic closure. Single-phase friction factor study uses Darcy 64/Re (1–2000), smooth-pipe Blasius 0.3164/Re^0.25 (4000–100000), no transition result and no geometry inputs. f Re² is a dimensionless scaled loss. Zero flow has undefined friction factor and zero scaled loss. Absolute-pressure subtraction is an algebraic sign classification only; no wall stress or strength assessment.

Uniform marginal uncertainty for G and deltaT; common/anticommon sample with probability abs(rho), independent otherwise. This mixture has population Pearson rho for nondegenerate marginals. Mean E[Q] = G0 deltaT0 + rho a b/3 for half-widths a,b. Four corners bound product on the full rectangle even if correlation restricts its support. Percentiles describe the assumed distribution, not a confidence or safety interval. Model discrepancy and numerical error are separate.

Abstract transient H' = P - G(T(H)-Tamb) with piecewise linear enthalpy-temperature relation and an optional constant-temperature latent-energy plateau. Backward Euler uses the analytic monotone piecewise implicit solve, signed heat loss, and a same-step discrete balance. The zero-latent exact reference is exponential relaxation (or an adiabatic ramp for G=0); separate phase-plateau heating and cooling synthetic references. Initial phase fraction zero at exact phase temperature. Step-halving difference is a convergence indicator, not a rigorous bound. Temperature domain -100 to 200 °C is an abstract numerical study constraint, not a physical safe operating envelope.

## Legacy audit

Historical code retains two Antoine fluids with explicit ranges but an optional extrapolation switch. Original included latent heat correlations have listed bounds not enforced by hvap; liquid density linear/clamped, viscosity exponential, surface tension scaled power, vapour density ideal-gas, gamma and vapour viscosity constants. Constants include R=8.314462618 J/mol/K, g=9.80665 m/s²; mm to m, bar to Pa, kJ/mol to J/kg, degrees to radians; circular cross-section and wick annulus assumptions. Vapour friction is Darcy laminar/Blasius turbulent with abrupt transition and no zero-flow factor; sonic formula and empirical flooding correlation are not independently validated; wick return uses a Darcy liquid-loss plus vapour-loss bisection bounded by sonic screening. Inventory uses nominal geometric volume and approximate liquid density, not a two-phase inventory balance. Mechanical hoop screen only covers positive gauge and incorrectly allows missing/non-finite results in autosizing; negative gauge collapse not evaluated. Heuristic scores, starting-point sizing, and fill guidance have no qualification. These functions are not exported by the new workbench. Historical Antoine fits remain unmodified and are not presented as authenticated or active successor models. Historical adverse fixtures document behavior rather than endorsing it.

## Qualification

Authoring JavaScript isolate executed all 65 core assertion rows; 65 passed. These exercise knots, withheld values, continuity, domain refusal, dimensional identities, analytical thermal cases, uncertainty and reproducibility, and transient convergence/energy balance. See `qualification/authoring-results.json`. This does not substitute for independent runtime qualification. Re-run `node tests/qualify.mjs` (Node 18+). This separately checks byte-preservation and historical adverse fixtures. `node tests/browser-check.mjs` requires local Playwright plus Chromium/Firefox; launch and import/export evidence is pending until actually executed. Optional `python tests/compare_coolprop.py` requires CoolProp; missing dependency is explicit NOT RUN. Scientific reference tables have been manually transcribed; full second-person transcription audit, independent backend run, exhaustive interpolation bounds, and browser execution are admission blockers.

## Limitations / HOLD

Water only, bounded property domain; no validated flooding, entrainment, sonic, wick-capillary, charge, detailed phase-change coefficients, mechanical or pressure-vessel models. No claimed physical fidelity or construction guidance. No joints, material degradation, manufacturing defects, fatigue, collapse, code compliance, detailed spatial multiphase flow, or experimental calibration. Actual physical design decisions require separately qualified professional engineering assessment and validation.

## Published-head qualification additions

The final candidate stabilizes the analytic zero-conductance limit with expm1 and an explicit z=0 limit, checked against the closed-form default, exact zero, and subnormal conductance in the authoring isolate. The Node qualification runner adds a near-zero conductance assertion. The optional CoolProp comparison now calls the actual embedded model and compares all 11 outputs at 13 temperatures, using a diagnostic 1.5% relative threshold. CoolProp and the source tables share IAPWS-based scientific foundations; this is an independent software implementation comparison, not independent physical data. The 65-row original authoring evidence is preserved; the complete revised head requires fresh qualification. Browser execution is intentionally marked NOT RUN until actual logs are obtained. The local container has Chromium but cannot resolve the GitHub host to acquire the exact published artifact.

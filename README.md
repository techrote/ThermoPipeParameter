# ThermoPipeParameter — experimental thermal workbench

**Draft/HOLD.** Start with [`thermopipe_thermal_workbench.html`](thermopipe_thermal_workbench.html), the self-contained water-property and abstract thermal-network laboratory. Read [the scientific model and source ledger](docs/THERMAL_WORKBENCH_002.md) before interpreting any result. No fabrication sizing, working-fluid charging, operating envelope, pressure-vessel assessment, or physical safety assurance is provided by the successor.

## Historical README (preserved below for comparison only)

The original suite and the following historical description remain archival references. The legacy sizing suggestions and volatile-fluid recommendations are unqualified, and must not be used as physical construction or operation instructions.

# ThermoPipe Parameter Suite

A standalone, offline web application for estimating and exploring practical design parameters for copper heat pipes and gravity thermosyphons using **n-pentane** or **n-hexane** as the working fluid.

The tool is intended for **engineering exploration, parameter suggestion, sensitivity analysis, and early-stage design work**. It is not a pressure-vessel certification tool and should not be treated as a substitute for validated thermal-fluid simulation, pressure-vessel analysis, or experimental testing.

## Features

ThermoPipe Parameter Suite currently supports two simplified device families:

- **Wickless gravity thermosyphons**
- **Annular-wick heat pipes**

The application includes:

- Saturation-pressure calculation for n-pentane and n-hexane
- Latent-heat estimation
- Vapour mass-flow calculation
- Vapour velocity and Mach-number estimation
- Sonic-limit estimation
- Thermosyphon flooding-limit estimation
- Wick capillary-limit estimation
- Working-fluid charge volume and mass calculation
- Charge / fill-ratio sensitivity sweeps
- Common copper-tube diameter scanning
- Automatic tube-size suggestions based on user-selected design margin
- Positive-gauge-pressure hoop-stress screening
- Vacuum-state warnings
- Fluid comparison
- Pressure and transport-capacity charts
- Configuration import/export
- Copyable engineering-summary reports

The application is implemented as a **single dependency-free HTML/CSS/JavaScript file** and can be run locally in a modern browser.

## Working Fluids

The current fluid database includes:

- n-Pentane
- n-Hexane

Published NIST Antoine correlations are embedded directly into the application for vapour-pressure calculations.

The currently implemented Antoine ranges are approximately:

- **n-Pentane:** 268.8–341.37 K
- **n-Hexane:** 286.18–342.69 K

The application does not silently extrapolate those correlations outside their published ranges. Extrapolation must be explicitly enabled by the user.

Latent-heat correlations are also included.

Other fluid properties, including liquid density, vapour density, viscosity and surface tension, currently use reduced-order engineering approximations anchored to representative values.

For higher-fidelity design work, these approximations should eventually be replaced with temperature-dependent saturated-property data from sources such as:

- NIST
- REFPROP
- CoolProp

## Fill Ratio

The application deliberately does **not** define one universal optimal working-fluid fill ratio.

Experimental heat-pipe and thermosyphon literature shows that optimum charge depends strongly on:

- Device geometry
- Evaporator volume
- Condenser geometry
- Working fluid
- Heat flux
- Operating temperature
- Orientation
- Surface wettability
- Wick structure
- Internal flow regime
- Definition of fill ratio itself

For that reason, the application treats fill ratio as a **design variable** and provides a sensitivity sweep rather than presenting a misleading single optimum.

The resulting values should be interpreted as candidate starting regions for further simulation and experimental validation.

## Thermosyphon Limits

The thermosyphon model treats several physical limits separately.

The current implementation evaluates:

- Vapour-flow capacity
- Sonic limit
- Flooding / entrainment limit
- Working-fluid inventory

The flooding calculation uses a reduced-order Faghri-style relationship based on quantities including:

- Vapour density
- Liquid density
- Surface tension
- Gravity
- Tube diameter
- Bond number

Other thermosyphon limits may become dominant in real hardware, including:

- Dryout
- Boiling limit
- Critical heat flux
- Condenser limitations
- Counter-current flow instability
- Local entrainment
- Startup transients

These are candidates for future versions.

## Wick Heat-Pipe Model

For wick-based heat pipes, the application currently includes a simplified capillary-limit model.

The calculation compares available capillary pressure against estimated pressure losses associated with:

- Liquid return flow
- Vapour flow
- Gravity head

This is intended as a screening model rather than a detailed wick-network solver.

Future versions could add explicit models for:

- Sintered powder wicks
- Screen mesh
- Grooved wicks
- Arteries
- Composite wicks
- Permeability
- Effective pore radius
- Wick porosity
- Wick saturation
- Contact-angle dependence

## Copper Tube Sizing

The application can scan a set of common copper tube diameters and estimate the smallest geometry capable of meeting a specified heat-transfer target with a user-defined safety margin.

Tube sizing considers the currently implemented transport limits rather than relying only on heat flux or wall conduction.

This makes it useful for rapidly exploring questions such as:

- How small can the vapour core reasonably be?
- Which tube diameters become vapour-flow limited?
- Where does flooding become dominant?
- When does a wick capillary limit become restrictive?
- How much working fluid is required?
- How does changing fluid alter the required geometry?

## Pressure Screening

The mechanical panel performs a simplified **thin-wall hoop-stress calculation** when internal saturation pressure produces positive gauge pressure relative to ambient.

This is only an initial screening calculation.

It does not constitute code-compliant pressure-vessel design.

When the internal saturation pressure is **below ambient pressure**, the application does not incorrectly apply the positive-pressure hoop-stress equation. Instead, it warns that the tube is operating under external pressure and therefore requires a separate collapse / buckling analysis.

Important mechanical considerations not yet fully modeled include:

- External-pressure buckling
- End-cap stress
- Brazed or soldered joint strength
- Local stress concentration
- Tube ovality
- Annealing
- Temperature-dependent copper strength
- Fatigue
- Corrosion
- Manufacturing defects
- Pressure cycling
- Applicable pressure-equipment regulations

## Safety

Pentane and hexane are volatile and highly flammable hydrocarbons.

Any real device containing these fluids must be designed around appropriate controls for:

- Fire
- Vapour ignition
- Leakage
- Static discharge
- Hot surfaces
- Overpressure
- Vacuum collapse
- Material compatibility
- Joint integrity
- Filling and evacuation procedures
- Safe disposal

The calculations in this application are **design aids only**.

Do not use the program as the sole basis for constructing a sealed pressure-containing device.

## Engineering Philosophy

The application is intentionally structured as a **parameter-suggestion and sensitivity-analysis suite**, rather than a black-box optimizer.

Instead of reporting a single supposedly optimal design, it exposes the engineering trade-space:

- Working fluid
- Tube diameter
- Tube length
- Evaporator size
- Condenser size
- Heat load
- Operating temperature
- Orientation
- Fill ratio
- Wick parameters
- Design margin

This makes it more useful as an exploratory tool and allows questionable assumptions to remain visible.

## Running the Application

No installation or build step is required.

Open:

```text
thermopipe_parameter_suite.html
```

in a modern desktop browser.

The application does not require a server or internet connection.

## Current Model Limitations

The present version should be regarded as a reduced-order engineering model.

Major simplifications currently include:

- Approximate temperature-dependent transport properties
- Simplified vapour-pressure-loss modeling
- Simplified wick flow
- Simplified condenser and evaporator behavior
- No detailed boiling model
- No startup transient simulation
- No axial wall-conduction model
- No non-condensable-gas model
- No detailed two-phase CFD
- No finite-element structural calculation
- No external-pressure shell-buckling solver

These limitations are intentional so that the tool remains fast, understandable and useful for early-stage exploration.

## Suggested Roadmap

High-value future improvements include:

1. Replace approximate fluid properties with full temperature-dependent saturated-property tables.
2. Add CoolProp integration as an optional high-accuracy backend.
3. Add dryout, boiling and critical-heat-flux limits.
4. Improve thermosyphon entrainment and flooding correlations.
5. Add condenser heat-rejection models.
6. Add evaporator heat-flux and nucleate-boiling models.
7. Add dedicated wick presets and wick-property calculators.
8. Add external-pressure collapse calculations for copper tubing.
9. Add copper alloy / temper property databases.
10. Add custom tube geometry and wall-thickness libraries.
11. Add uncertainty propagation.
12. Add multi-variable parameter sweeps.
13. Add Pareto-front design optimization.
14. Add experimental-data calibration.
15. Add CSV export of all calculated states.

## References and Data Sources

The current implementation is based on established heat-pipe / thermosyphon engineering relationships and published thermophysical-property data.

Primary reference categories include:

- NIST Chemistry WebBook thermophysical-property data
- Antoine vapour-pressure correlations
- Latent-heat correlations
- Heat-pipe and thermosyphon design literature
- Faghri-style heat-pipe and thermosyphon limit formulations
- Published experimental studies of thermosyphon fill ratio and flooding behavior

Exact references and correlation provenance should be documented alongside each implemented model as the calculation suite evolves.

## Repository Structure

The current minimal repository can consist of:

```text
/
├── README.md
└── thermopipe_parameter_suite.html
```

Future versions may separate:

```text
/src
/data
/docs
/tests
/examples
```

once the codebase grows beyond the single-file prototype.

## License

Add the intended project license here.

If the repository is intended to remain permissive and reusable, common choices include MIT, BSD-2-Clause, BSD-3-Clause or Apache-2.0.

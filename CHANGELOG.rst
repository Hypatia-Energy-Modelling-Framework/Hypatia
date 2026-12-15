Release History
===============

0.2.0 (15/12/2022)
------------------
* **Enhancement**: GIS-based model configuration, enabling the
  specification of geographical coordinates for each node or region.

* **Enhancement**: Flexible investment planning, supporting both
  multi-year capacity expansion and single-year snapshot modelling.

* **Enhancement**: Flexible temporal resolution, including the option
  to downsample input time series to reduce computational complexity.

* **Enhancement**: Flexible Linear Programming (LP) and Mixed-Integer
  Linear Programming (MILP) optimization options, allowing investment
  capacities for each connection to be defined as multiples of various
  minimum investment capacity candidates.

* **Enhancement**: Advanced storage operation modelling, supporting
  both short-term and long-term storage across different temporal
  resolutions and modelling horizons.

* **Enhancement**: Integrated global sensitivity analysis module based
  on the SALib Python package, enabling the assessment of the impact
  of key uncertain model parameters on optimization results.


0.1.1 (04/02/2022)
------------------
* **Bug**: Total capacity plot duplicating regions solved (issue #1).
* **Bug**: Results overwrite bug fixed (issue #3).
* **Enhacement**: Parameter sheets order modfied (issue #4)
* **Enhacement(backward-incompatible)**: Activity and capacity units and CO2 emission table added to the global set files (issue #5)
* **Enhacement**: autocompiled config file with the names and units (issue #6).
* **Enhacement**: Parameter sheet names' error handling improved (issue #7)
* **Docs**: Doc modification (example gallery, building a model,...).

Release History
===============

Unreleased
----------

0.3.0 (December 2026)
---------------------
First release with the SESAM line on ``main``. Developed at SESAM in ``SESAM-Polimi/Hypatia-polimi``
from the common base of February 2023, this line adds, among other things: constraints organised as
one class each, with optional constraints switched on by name; least-emission and cost-emission
runs (``run_MinEm``, ``run_MO``); CO2 capture and negative emission factors; unit commitment with
integer units, ramp limits, minimum output, the operating range of CHP plants and electrolysers;
storage cycles of a length set by the user, with depth of discharge; caps on groups of technologies,
land use and a minimum renewable share; unmet demand at a penalty. Versions 0.2 and 0.2.1 carry
the line developed at VITO-EnergyVille and are kept on the ``v0.2`` branch; their features come
into ``main`` one pull request at a time. The changes below were made in 2026, before this
release.

* **Repository**: the SESAM line, developed in ``SESAM-Polimi/Hypatia-polimi`` since 2023, is
  merged into ``main`` of ``Hypatia-Energy-Modelling-Framework/Hypatia`` with its full history and
  becomes the base of version 0.3. Links, badges and install instructions point to the shared
  repository.
* **Run scripts**: every optional constraint is listed in the settings of ``run_planning.py`` and
  ``run_operation.py``, commented out with a one-line description, so a user sees what can be
  switched on. A test checks that the scripts list exactly the options Hypatia has.
* **Bug: plots in Jupyter without nbformat.** Inside a notebook every plot method also shows
  the figure inline, which plotly can do only with the ``nbformat`` package. Without it the plot
  stopped with ``Mime type rendering requires nbformat>=4.2.0`` and, since the HTML file was
  written after the inline display, no file was saved either. The HTML file is now written first;
  if the inline display fails, a warning says to install nbformat. ``nbformat`` is now among the
  dependencies.
* **Bug: models built wrongly with CVXPY 1.9.3 or later.** Annual totals (costs, emissions,
  captured emissions, global capacity) were summed starting from a column of zeros of shape
  ``(years, 1)``, while the terms added have shape ``(years,)``. Up to CVXPY 1.9.2 the result
  stayed a vector; from 1.9.3 CVXPY broadcasts like NumPy and the sum became a ``years x years``
  matrix. Models with captured emissions stopped with ``cannot reshape array`` in
  ``EmissionConsumedRegional``, and Planning models were built with an objective many times too
  large. The sums now start from a vector of zeros. With CVXPY 1.9.2 the built models are unchanged
  (all fingerprint cases identical), and the whole test suite also passes with CVXPY 1.9.4.
* **Bug: boolean storage skipped the last hour of each year.** In ``BooleanForStorage`` the slice
  ``[y*T : (y+1)*T - 1]`` left out the last time step of every year (the end of a Python slice is
  already excluded), so in that step a storage could charge and discharge at once. Only models with
  ``boolean_for_storage`` change (two fingerprint cases, in that constraint only). The big-M of
  1e20 stays, flagged for a future improvement.
* **Line investments as annuities**: in multi-region Planning models, investments in lines were paid
  in full in the year of the decision, with no salvage value, and the sheets ``Interest_rate`` and
  ``Line_Economic_life`` of the connections file were read but not used. Lines are now treated like
  technologies: annuities over the economic lifetime at the line's interest rate, discounted with
  the global rate, and a salvage value for technical life beyond the horizon. The default results
  add ``lines_salvage_investment_cost``. Fingerprints of the four multi-region planning cases
  updated: only line costs and the objective change, no constraint. The examples build no new line
  capacity, so their objectives are unchanged; models that build lines will see lower line costs
  when the economic lifetime extends beyond the horizon. Checked against an independent
  implementation (``tests/test_formulation.py``). Single-region models (the JRP) are unaffected.
* **Unmet-demand penalty as an input**: the cost of unmet demand (models with
  ``ensure_feasibility="Yes"``) is read from the new regional sheet ``Unmet_demand_penalty``, one
  value per demand carrier, so that carriers in different units can have different penalties. It
  was fixed at 1e10 in the code. The sheet is optional: parameter files without it read as before,
  with 1e10, so existing models (the JRP scenarios included) give the same results.
* **CHP operating range**: the power-to-heat constraint uses the efficiencies of the power and
  heat branches year by year; they were averaged over the modelled years. Identical results when
  the efficiencies are constant (all examples and the JRP scenarios).
* **Solver status**: results are kept for an optimal solution, and also, with a warning, for an
  inaccurate optimum or a run stopped by a limit (e.g. a time limit) with a feasible solution.
  With no usable solution (infeasible, unbounded, nothing found) ``run`` and ``run_MinEm`` now
  raise ``NoSolution`` with the solver status; they printed a message and left ``model.results``
  empty. A point of ``run_MO`` without a usable solution is skipped with a warning.
* **Bug: exact emission bounds in ``run_MinEm`` and ``run_MO``.** The second step of
  ``run_MinEm`` and the points of ``run_MO`` bounded the emissions at exactly the value found,
  which a solver can report infeasible (Atlantis with HiGHS). ``run_MinEm`` then built a relaxed
  problem (factor 1.000695262) but never solved it, and returned results full of ``None``;
  ``run_MO`` lost the point. Every bound now has a relative slack of 1e-6
  (``Build.emission_bound``). On Neverland the costs move by about 1e-6 relative.
  ``run_MinEm`` on an ``optimization="Single"`` model raises ``ValueError`` (it printed "Wrong run
  function"). The four solve methods share two helpers instead of four copies of the result
  collection.
* **Bug: variable cost of lines with three or more regions.** ``utility.line_varcost`` tested the
  same line name in its ``if`` and ``elif``, so a region importing over a line named after the
  other region first was charged the variable cost of the last line processed: right by chance
  with two regions, wrong with three or more, and an ``UnboundLocalError`` when the first region
  of the ``Regions`` table was not the first alphabetically. Models with one or two regions are
  unchanged (all fingerprints identical). Test on a three-region case
  (``tests/unit/test_line_varcost.py``).
* **Input checks and clearer errors** (no change to the model built from valid inputs; all
  fingerprints unchanged):

  - an Operation model with several years stops when created, instead of failing at the solve
    with a CVXPY message;
  - a region without a Demand technology stops with a message naming it (it raised
    ``KeyError: 'Demand'``);
  - time-step fractions that do not add up to one give a warning;
  - a year without a row in a capacity-group limit sheet now means no limit for that year (it
    made the solve fail with "Problem data contains NaN");
  - a parameter file holding a filled sheet of an optional constraint that is not enabled gives a
    warning (the sheet was ignored silently: the cause of the 2.5 % difference in the RES-4 rerun
    without ``chp_operating_range``). Sheets left at their default values do not warn;
  - ``to_csv`` creates missing parent folders; with ``force_rewrite=True`` it empties the folder
    first, so no file of an earlier run is left, but only if the folder holds nothing but CSV
    files. An existing empty folder no longer needs ``force_rewrite``. An unknown
    post-processing module is reported before anything is written;
  - ``run_MO`` checks ``optimization="Multi"`` and ``number_solutions >= 2`` before solving, and
    stops with the solver status if the least-cost or least-emission run fails (it failed with
    ``TypeError`` or ``NameError``).
* **Run scripts**: the class scripts ``Run_Planning_MO.py`` and ``Run_Operation_MO.py`` moved out
  of the package to ``scripts/`` (``run_planning.py``, ``run_operation.py``), together with
  ``Tema.json``. They now have one settings block (model folder, optimisation, optional
  constraints, solver), paths relative to the script, copy their example on the first run, and
  are tested (``tests/test_scripts.py``).
* **Example data**: Atlantis had a technical lifetime of 1 year for every technology (the
  template default) with an economic lifetime of 20 years, so capacity built in one year was gone
  the next while its annuities ran for 20 years. Technical lifetimes are now 20 years. The
  least-cost solution now builds renewable capacity from 2026 and the objective falls from
  1.478e10 to 6.528e9. Fingerprint and objective reference updated; only
  lifetime-dependent items changed (total and decommissioned capacity, fixed costs, salvage value,
  the constraints on capacity, the objective). The Excel file was edited at the XML level, so the
  cached values of the formulas in the other sheets are untouched.
* **Documentation**: rewritten. New user guide (concepts, building a model, input reference,
  optional constraints, unit commitment, running and results), two tutorials whose scripts are run
  by the tests (``doc/examples``), the complete model formulation with units, defaults and a
  plain-language description of every constraint, review notes on points of the code that may not
  be intended, and a developer guide. The tables of input sheets and the map from constraint
  classes to equations are generated from the code at every build (``doc/tools``);
  ``tests/test_docs.py`` fails when a sheet or constraint is undocumented, and
  ``tests/test_formulation.py`` checks the main equations against an independent implementation.
  New README, ``CONTRIBUTING.md``, issue and pull request templates. The pages of the previous
  documentation and their images were removed (still in the git history);
  ``README_INPUT_EXCEL.md`` and ``README_MODULAR_UNIT_COMMITMENT.md`` were merged into the user
  guide.
* **Bugs**:

  - Line decommissioning (``line_decommissioned_capacity`` and its cost) was always zero: a hidden
    ``TypeError`` behind a bare ``except``. Fixed; technologies and lines now share one function.
    Results of multi-region planning models change accordingly; constraints and objectives of the
    examples do not (their line decommissioning costs are zero).
  - ``electrolysis_consumption`` crashed on models without an ``Electrolysis`` technology, and in
    multi-region models a region without electrolysers reused the previous region's consumption.
  - ``plot_hourly_prod_by_tech`` failed with its default dates (read by pandas as year 1); errors in
    the dates now keep their cause.
  - Removed the unused ``utility._calc_production_overall``.
* **pandas 2**: ``salvage_factor`` wrote a column-shaped (n, 1) array into a DataFrame column
  (``FutureWarning: Setting an item of incompatible dtype``, an error in a future pandas). Values
  were correct; the array is now flattened. The legacy tests no longer write decimals into
  integer tables. Deprecation warnings triggered by Hypatia's code or by the tests are now test
  errors (``pytest.ini``); those raised inside other libraries stay ignored.
* **Environment**: tested on Python 3.11 with CVXPY 1.9.2, NumPy 2.4, SciPy 1.17 and pandas 2.3
  (the CVXlab stack, ``ci/requirements.txt``). The previous stack (Python 3.10, CVXPY 1.1.18,
  ``ci/requirements-legacy.txt``) is still tested in CI and will be dropped in a later release.
  All 15 build fingerprints and all example objectives are the same on both stacks.
  ``setup.py`` now lists CVXPY as a dependency (it was missing), allows recent xlsxwriter
  (parameter templates checked identical) and requires Python 3.10 or later.
  ``cp.reshape`` calls state ``order="F"``, the current default that CVXPY plans to change.
  README installation instructions updated.
* **Tests**: legacy tests ran SciPy without choosing a method, so the algorithm changed with the
  SciPy version; they now use HiGHS, compare with a tolerance instead of exact equality, and no
  longer use ``DataFrame.append`` (removed in pandas 2).
* **Bug (numpy 2)**: ``decomcap`` hid every error behind a bare ``except: pass``. With numpy 2,
  ``int()`` of a one-element array raises, so all decommissioned capacity (and its cost) silently
  became zero. The retirement year is now computed explicitly; results on the current environment
  are unchanged. Hand-checked unit test added.
* **cvxpy compatibility**: in-place ``+=`` on cvxpy expressions (47 places) rewritten as
  ``a = a + b``, which cvxpy >= 1.4 requires. Same expressions are built (fingerprints unchanged).
  Removed the unused file ``EmissionConsumedRegional - semi original.py``.
* **Tests**: build fingerprint (``tests/fingerprint.py``, ``tests/test_build_fingerprint.py``).
  Every constraint, objective and result expression of 15 models is evaluated without solving, at
  zero and at a random point, and compared with stored references (``tests/data/fingerprints``).
  This catches changes the objective tests cannot see: constraints not binding at the optimum and
  code no example builds. A new feature model (``tests/data/feature_model``, generated by
  ``tests/data/make_feature_model.py`` from Neverland) builds MILP capacity, ramp limits, minimum
  power output and capacity groups; a test checks that every constraint class is covered.
* **Enhancement**: ``load_example(..., optional_constraints=[...])`` to load an example with other
  optional constraints than its default. ``BuildModel.constraints_by_class`` keeps the built
  constraints grouped by class. ``Constraint.get()`` returns an empty list (it returned ``{}``)
  when a constraint does not apply to the model.
* **Bug**: ``Model.create_config_file`` failed with ``NameError: pd`` (pandas not imported in
  ``core/main.py``).
* **Cleanup**: ``Build.py`` tested ``optimization == Multi or MinEm``, which is always true; total
  emissions are now computed unconditionally, as they in fact always were (no change in results).
  Internal key ``golabl_storage_cyclic_boundary`` renamed ``global_storage_cyclic_boundary``
  (sheet names unchanged, input files unaffected).
* **Tests**: test suite moved to a top-level ``tests/`` folder and run with pytest
  (``pytest``; slow examples with ``pytest -m slow``). Regression tests check the objective of
  every example against reference values (Gurobi, 19 October 2026). GitHub Actions runs the fast
  tests on every pull request with the pinned environment in ``ci/requirements.txt``.
  Old tests updated to the current ``ModelSettings`` signature; 18 tests and 3 files that compared
  cvxpy internals or used removed parameters were deleted (see git history).
* **Enhancement**: optional constraints (``chp_operating_range``, ``production_ramp``,
  ``min_tech_power_output``, ``electrolysis_consumption``, ``boolean_for_storage``)
  are now enabled per model with ``Model(..., optional_constraints=[...])`` instead
  of uncommenting lines in ``ConstraintList.py``. The default (none enabled) builds
  the same problem as before. The JRP Nucleare runs correspond to
  ``optional_constraints=["chp_operating_range"]`` (tag ``jrp-nucleare-v1``).
* **CHPOperatingRange**: the number of CHP groups is the number of rows in the
  ``CHP_variable_techs_selection`` sheet (it was fixed to 5 in the code). Multi-region models now
  work: the global template used a key the constraint did not read. Missing or invalid
  efficiencies raise an error instead of silently producing NaN coefficients. Debug prints removed.
* **Parameter templates** can declare ``"variable_index": True``: the rows are user-defined and
  only the columns are validated.
* **Bug**: models without storage technologies failed with ``KeyError: 'storage_cyclic_boundary'``
  (the storage cycle parameter was read even when no region has storage). All examples were affected.
* **Bug**: multi-region models with transmission lines could not be solved by LP solvers: line
  efficiency ``eff ** (length / 100)`` was written with ``cp.exp`` on input data, which cvxpy turned
  into an exponential cone. Now computed with numpy (same values).
* **Examples**: all examples load again. Missing parameter sheets added with their default values
  (which leave the related constraints inactive); Atlantis and Neverland restored from the old main.
  ``available_examples()``, ``load_example(name)`` and ``download_example(name, path)`` are exported
  from ``hypatia`` and work with every example folder.
* **Feature**: upper limits on the total and new capacity of user-defined groups of
  technologies, summed over regions (``TotalCapacityGroup``, ``NewCapacityGroup``).
  Groups go in the sheet ``Capacity_group_membership`` (Group, Technology) and limits in
  ``Max_totalcap_group`` / ``Max_newcap_group`` (Group, Year, value), in the regional
  parameter file for single-region models and in the global file for multi-region ones.
  Years use the model year codes (e.g. ``Y0``). Without these sheets nothing changes.
* **Bug**: EmissionCapRegional/Global, LandUsageGlobal and RenewableProductionRegional/Global
  built an invalid constraint (numpy array instead of cvxpy) when no matching term existed,
  and recognised the electricity carrier only if named exactly ``Electricity``. Fixes from
  May 2026 (old main, ``6b53b2c`` and ``fee908b``) brought over; carrier names are now
  matched ignoring case and surrounding spaces (``Electricity``, ``Power``).
  ``Final_electricity`` is still not treated as electricity.
* **Refactoring**: shared helpers in ``constraints/_terms.py`` replace five local copies;
  terms are summed with ``a + b`` instead of ``a += b``, which recent cvxpy rejects.
* **Bug**: ``print(model)`` failed because ``Model`` had no ``settings`` attribute;
  ``Model.settings`` is now a read-only property.

0.1.2 (28/06/2024)
------------------
* **Metadata**: copyright line in ``LICENSE`` and author affiliations in ``.zenodo.json``.

0.1.1 (04/02/2022)
------------------
* **Bug**: Total capacity plot duplicating regions solved (issue #1).
* **Bug**: Results overwrite bug fixed (issue #3).
* **Enhacement**: Parameter sheets order modfied (issue #4)
* **Enhacement(backward-incompatible)**: Activity and capacity units and CO2 emission table added to the global set files (issue #5)
* **Enhacement**: autocompiled config file with the names and units (issue #6).
* **Enhacement**: Parameter sheet names' error handling improved (issue #7)
* **Docs**: Doc modification (example gallery, building a model,...).

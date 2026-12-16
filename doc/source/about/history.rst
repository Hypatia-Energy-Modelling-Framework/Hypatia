.. _history:

History and credits
===================

Hypatia was created in the `SESAM group <http://sesam.polimi.it/>`_ of the
Department of Energy of Politecnico di Milano by Negar Namazifard and
Mohammad Amin Tahavori, under the scientific coordination of Emanuela
Colombo. `EnergyVille <https://www.energyville.be/>`_ (KU Leuven, VITO, imec
and UHasselt) later joined its development, with Pieter Vingerhoets and Erik
Delarue as co-coordinators there, and the framework is still developed at
VITO-EnergyVille today (see below). The repository is
`Hypatia-Energy-Modelling-Framework/Hypatia <https://github.com/Hypatia-Energy-Modelling-Framework/Hypatia>`_.

It was designed as a model that would

* read its inputs from Excel files, so that they can be prepared and checked
  without programming;
* cover both the hourly operation of an energy system and its investments
  over many years, with annuities based on the economic lifetime and
  interest rate of each technology;
* represent many kinds of technologies (supply, conversion, transmission,
  storage) and several sectors together (power, heat, transport, hydrogen);
* model one region or many, with trade of every carrier between regions;
* accept any time resolution within a year;
* keep a transparent, open source code written with `CVXPY
  <https://www.cvxpy.org>`_ [Diamond2016]_, a language close to the
  mathematical formulation, rather than the more common Pyomo.

Hypatia draws on OSeMOSYS [Howells2011]_, Calliope
[Pfenninger-Pickering2018]_ and TIMES [Loulou2005]_.

Two lines of development
------------------------

From 2023 Hypatia has been developed in two places.

At VITO-EnergyVille, Negar Namazifard and Mohammad Amin Tahavori continue to
maintain, develop and extend the framework in this repository, driven by the
needs of their research projects. Their work released as version 0.2
includes, among other things, investment in transmission lines as discrete
units (MILP), a snapshot mode, model years that each stand for several years,
the initial state of charge of storage, downsampling of time series and
sensitivity analysis with SALib.

At SESAM, where Hypatia is used for research on national energy scenarios and
for teaching, the development continued from 2023 to 2026 in a separate
repository, `SESAM-Polimi/Hypatia-polimi
<https://github.com/SESAM-Polimi/Hypatia-polimi>`_. In December 2026 that line
was merged into the main branch of this repository, with its full history,
and became the base of version 0.3; the SESAM repository was then archived.
The code of this line was restructured in 2022 by Amedeo Felice Alberio,
Gianluca Pellecchia and Matteo Rocco. Contributors to it include:

* Khaled Gad: code development and maintenance;
* Gianluca Pellecchia: code development;
* Francesco Cruz Torres: code development;
* Tommaso Zacconi: storage (depth of discharge, cyclic boundary) and
  emission constraints;
* Luigi Malco Rossi: modular unit commitment;
* Nicolò Stevanato: code maintenance, tests and documentation;
* Emanuela Colombo: scientific coordination.

From version 0.3 both groups develop Hypatia in this repository and share
its maintenance. The features of version 0.2 come into the main line one
pull request at a time, and each release keeps its own documentation.

The full list of contributions is in the history of the repository and in
the :ref:`changelog`.

Acknowledgements
----------------

The authors of the original framework thank Professor Emanuela Colombo for
her supervision and support, and Steven Diamond for his help in
understanding and using CVXPY.

References
----------

.. [Diamond2016] Diamond, S., & Boyd, S. (2016). CVXPY: A Python-embedded
   modeling language for convex optimization. *Journal of Machine Learning
   Research*, 17(83), 1-5.
.. [Howells2011] Howells, M., Rogner, H., Strachan, N., Heaps, C.,
   Huntington, H., Kypreos, S., et al. (2011). OSeMOSYS: the open source
   energy modeling system. An introduction to its ethos, structure and
   development. *Energy Policy*, 39(10), 5850-5870.
.. [Pfenninger-Pickering2018] Pfenninger, S., & Pickering, B. (2018).
   Calliope: a multi-scale energy systems modelling framework. *Journal of
   Open Source Software*, 3(29), 825.
.. [Loulou2005] Loulou, R., Remme, U., Kanudia, A., Lehtila, A., &
   Goldstein, G. (2005). *Documentation for the TIMES model, part II*.
   Energy Technology Systems Analysis Programme (ETSAP).

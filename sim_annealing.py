"""Search the topology space with simulated annealing.

Start from a small valid topology and fit its parameters through
optimization.py. Propose a neighboring topology using a seeded random
generator and allowed edits such as adding or removing an edge or changing
its regulatory sign. Define moves for adding and removing internal nodes
within the shared graph limits. Fit every valid proposed topology before
comparing its score to the score of the current topology.

Accept improvements and use a temperature-dependent Metropolis rule for
worse proposals. Specify the starting temperature, cooling schedule, and
stopping conditions, including the total simulation budget. Keep the best
fitted candidate seen as well as the current candidate.

Return the best topology and parameters, the approximation error, node and
edge counts, and the same simulation-count trace as beam search. Record
the random seed and enough run settings to reproduce each trial. The later
experiments.py and evaluation.py milestones should compare both searches
under matched budgets and report how the fitted solutions respond to
parameter perturbations.

Open decisions: the proposal move probabilities, initial temperature,
cooling schedule, and stopping threshold.

Sources:
- info/NPMP_2026_2027_navodila.pdf, section 2.2
- info/NPMP_bio_teme_2026_2027.pdf, slide 4
- kirkpatrick1983annealing bibliography entry for simulated annealing and the temperature-dependent acceptance rule
"""

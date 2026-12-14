"""Simulate an abstract gene regulatory network.

Represent a topology as a directed graph with signed activation and repression
edges, one fixed external input, one designated output, and optional internal
nodes. Define valid edges, node and edge limits, and a stable topology key
that supports candidate deduplication and deterministic parameter ordering.
Use the same graph rules in beam search and simulated annealing.

Use the reduced deterministic ODE model in the course notes. Give each
dynamic node one concentration state, with basal production, regulated
production, and first-order decay. Use continuous Hill activation and
repression curves. For the initial model, sum incoming regulated production
terms and document the behavior of a node without regulators. Keep kinetic
parameters separate from the graph and document units or normalization.

For each sampled input, hold that input constant and start from the same
declared initial state. Return one steady-state output per input, in sample
order. Specify the integration horizon and convergence criterion and report
failed or nonconvergent simulations explicitly. First verify the response of
a single-edge network, then use the x-squared target from main.py.

Open decisions: allowable feedback and topology limits, model units or
normalization, and the steady-state convergence tolerance and time limit.

Sources:
- info/NPMP_2026_2027_navodila.pdf, Appendix A and Appendix B.4
- info/NPMP_bio_modeliranje.pdf, slides 31-33 and 60-63
- weiss:1997 bibliography entry for Hill curves
"""

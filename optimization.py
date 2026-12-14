"""Fit kinetic parameters for a fixed topology.

Provide a shared, bounded, gradient-free fitting procedure for both topology
searches. Take a topology, sampled inputs and target outputs, a seed, and a
simulation budget. Derive a stable parameter layout from the topology and
justify bounds and units using Appendix C of the course notes. Document
how normalized input and output scales relate to that choice.

Evaluate each parameter trial by simulating the network across the input
samples and comparing predicted and target outputs. Mean squared error is
the proposed starting loss. Specify a consistent policy for failed or
nonconvergent simulations. Define a shared candidate score that balances fit
with node and edge counts, and expose the raw error and counts separately.

Return the best valid parameters, predictions, raw loss, candidate score,
and fitting diagnostics. Count each attempted simulator run for one input,
including failed attempts, and track objective evaluations separately.
Honor the remaining simulation budget and report when no valid fit was
obtained. Apply the same fitting settings and budgets per topology to both
searches for the initial comparison.

Open decisions: the fitting method, the budget per topology, and the
weights on node and edge counts. Bounded random sampling is a candidate
baseline. Try it on a small network before deciding whether to use a more
involved optimizer. Use the same fitting procedure for both searches.

Sources:
- info/NPMP_2026_2027_navodila.pdf, section 2.2 and Appendix C
- info/NPMP_bio_teme_2026_2027.pdf, slide 4
- sun:2012 bibliography entry for metaheuristic parameter fitting in systems biology
"""

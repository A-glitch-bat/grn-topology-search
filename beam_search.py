"""Search constructively with a configurable beam width.

Start from a small valid seed topology. At each depth, expand the surviving
candidates with allowed constructive edits, such as adding a regulatory edge
or inserting an internal node on an existing path. Define the allowed edits
and topology size limits in terms of the shared graph rules. Deduplicate
equivalent candidates before spending simulations on parameter fitting.

Fit the kinetic parameters of every candidate through optimization.py.
Rank the fitted candidates by the shared score, document tie-breaking, and
retain at most the configured beam width for the next depth. Running this
same procedure with width one gives the greedy baseline. Track the best
fitted candidate across all depths.

Stop when the beam cannot expand, the depth limit is reached, or the
simulation budget is exhausted. Return the best candidate and its fitted
parameters, plus its error, node and edge counts, and a trace of progress
against cumulative simulation count. Expose targets, widths, and budgets
for the later experiments.py milestone.

Open decisions: which widths above one to compare, which constructive
edits to allow, and how to break score ties.

Sources:
- info/NPMP_2026_2027_navodila.pdf, section 2.2
- furcy2005beam bibliography entry, section 2 of the paper for standard beam search
"""

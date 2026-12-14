# Automatic topology search of gene regulatory networks (GRNs) for continuous function approximation using beam search and simulated annealing

The project compares two topology search approaches: constructive search using beam search and stochastic search using simulated annealing. Greedy search is used as the baseline configuration of beam search (beam width = 1).

The objective is to discover compact GRN topologies and their corresponding kinetic parameters that approximate predefined continuous functions.

## Implementation milestones

- **0. `main.py`** - initial experimental setup, target function definition, input sampling and basic visualization
- **1. `grn.py`** - definition of the gene regulatory network, topology representation, Hill functions and mathematical model
- **2. `optimization.py`** - gradient-free optimization of kinetic parameters for a given topology
- **3. `beam_search.py`** - implementation of constructive topology search with configurable beam width, including greedy search
- **4. `sim_annealing.py`** - implementation of simulated annealing for topology search
- **5. `experiments.py`** - execution of experiments using different target functions and search configurations
- **6. `evaluation.py`** - evaluation and visualization of approximation accuracy, topology complexity, computational cost and robustness

# Experiment Cases

Ready-to-use ideas for studying how ACO parameters affect tour quality. Change one factor at a time and keep the rest fixed (the random seed is fixed, so runs are comparable).

| Case | Question | Vary | Keep fixed (suggested) |
| ---- | -------- | ---- | ---------------------- |
| 1. Colony size | Do more ants help? | Ants: 10, 20, 50, 100 | α=1, β=5, ρ=0.05, Q=2, iterations=200 |
| 2. Pheromone vs. heuristic | How greedy should ants be? | α/β: 1/1, 1/3, 1/5, 3/2 | Ants=20, ρ=0.05, Q=2 |
| 3. Evaporation | How fast should trails fade? | ρ: 0.01, 0.05, 0.1, 0.5 | Ants=20, α=1, β=5 |
| 4. Deposit strength | Does Q matter? | Q: 0.5, 1, 2, 5 | Ants=20, α=1, β=5, ρ=0.05 |
| 5. Iteration budget | When does the search plateau? | Max time: 50, 100, 200, 500 | Everything else |
| 6. Scaling | How does difficulty grow? | Instance size (e.g. 10, 52, 100+ cities) | Same parameters |

## Reading the results

- **Improvement (%)** shows how much better than the initial random best the search got; compare it across rows of the same instance only.
- **Time (column J)** is the iteration of the last improvement. If it is close to *Max time*, the run had not converged — increase the iteration budget.
- Identical *Best* values across several rows usually mean the (small) instance has been solved to the optimum for that setting.

The files in `results/` show the shape of the output with **illustrative numbers** on `examples/sample-10.tsp`; they were not produced by a run of the application.

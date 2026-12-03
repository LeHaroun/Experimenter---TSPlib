# Architecture

```
MainWindow (WPF, drag & drop)
   │  reads rows 6.. of worksheet 1 via Excel COM interop
   ▼
Ant_Colony_Optim_TSP(file, α, β, ρ, Q, cities, ants, maxTime)
   │  ReadProblem → distance matrix
   │  InitAnts → BestTrail → BestInitial
   │  loop maxTime: UpdateAnts → UpdatePheromones → keep best
   ▼
Time, BestInitial, Best, Trail  ──► written back to columns J–M
```

## Source files (`Experimenter/`)

| File | Role |
| ---- | ---- |
| `MainWindow.xaml(.cs)` | UI, Excel reading/writing, experiment loop |
| `Ant_Colony_Optim_TSP.cs` | Solver used by the UI; reads a TSPLIB file and runs ACO |
| `Ant_Colony_Optim.cs` | Original ACO implementation (MSDN article), kept as an alternative |
| `Dynamic_Ant_Colony_Optim.cs` | Dynamic variant, kept as an alternative |
| `ParseJson.cs` | Extracts a travel distance from a JSON string (not used by the UI) |
| `App.xaml(.cs)`, `Properties/` | Application bootstrap and settings |

## Algorithm summary

Each iteration every ant builds a tour, choosing the next city with probability proportional to `pheromone^α × (1/distance)^β`. Pheromone then evaporates by factor ρ and each ant deposits `Q / tourLength` on the edges it used.

## Switching solvers

In `MainWindow.ReadFile`, replace the `Ant_Colony_Optim_TSP` instantiation with `Ant_Colony_Optim` or `Dynamic_Ant_Colony_Optim`; the constructor signature is the same and the same properties (`Time`, `BestInitial`, `Best`) are read.

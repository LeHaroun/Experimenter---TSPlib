# Experimenter — TSPlib

A Windows desktop (WPF) benchmarking tool for running batches of **Ant Colony Optimization (ACO)** experiments on **Traveling Salesman Problem (TSP)** instances in [TSPLIB](http://comopt.ifi.uni-heidelberg.de/software/TSPLIB95/) format. Experiments are described in an Excel template; drop the file on the app and results are written back into the same workbook.

## Table of Contents

- [Features](#features)
- [How It Works](#how-it-works)
- [Requirements](#requirements)
- [Getting Started](#getting-started)
- [Usage](#usage)
- [Excel Template Layout](#excel-template-layout)
- [ACO Parameters](#aco-parameters)
- [Examples & Results](#examples--results)
- [Documentation](#documentation)
- [Project Structure](#project-structure)
- [Contributing](#contributing)
- [License](#license)
- [Acknowledgements](#acknowledgements)

## Features

- **ACO solver for TSP**, based on the ACO implementation from the MSDN Magazine article (see [Acknowledgements](#acknowledgements)).
- **TSPLIB parsing** of standard problem files, using the TspLibNet and HeuristicLab TSPLIB libraries.
- **Batch experiments via Excel:** one row per experiment, each with its own instance, number of ants and parameters.
- **Automatic result reporting:** run time, initial best tour length, final best tour length and percentage improvement are written back to the workbook.
- **Drag-and-drop UI** with progress feedback.
- **Multiple solver variants** (standard, TSPLIB-backed and dynamic ACO) in the source.

## How It Works

1. You fill in an Excel template with one experiment per row.
2. You drop the workbook onto the Experimenter window.
3. The app reads each row, loads the TSP instance, runs ACO with the given parameters, and saves the results in the same row.

## Requirements

- Windows
- Visual Studio (2013 or later) with .NET Framework 4.5
- Microsoft Excel (used through COM interop to read and write the template)
- A set of TSPLIB instance files (e.g. from the [TSPLIB95 site](http://comopt.ifi.uni-heidelberg.de/software/TSPLIB95/tsp/))

## Getting Started

```sh
git clone https://github.com/LeHaroun/Experimenter---TSPlib.git
```

Open `Experimenter.sln` in Visual Studio, build the solution, and run the `Experimenter` project. The required libraries (`TspLibNet`, `HeuristicLab.*`, `ICSharpCode.SharpZipLib`) are shipped in `Experimenter/bin/Debug`; if the build cannot resolve the `HintPath` entries in `Experimenter.csproj`, re-point them there. See the [usage guide](docs/usage.md) for details.

## Usage

1. Prepare an Excel template following the [layout below](#excel-template-layout).
2. Launch the application.
3. Drag the template onto the window ("Drop The Excel Template Here").
4. The app reports the number of experiments found and shows progress as each problem is solved.
5. When it finishes, open the workbook to read the results.

## Excel Template Layout

The first worksheet is used. Experiments start at **row 6** and continue until the first empty cell in column A.

| Column | Field | Type | Description |
| ------ | ----- | ---- | ----------- |
| A | Experiment | any | Experiment label; an empty cell ends the list |
| B | Instance | text | Path to the TSPLIB problem file |
| C | Cities | integer | Number of cities |
| D | Ants | integer | Number of ants (agents) |
| E | Alpha (α) | number | Pheromone influence |
| F | Beta (β) | number | Heuristic (distance) influence |
| G | Rho (ρ) | number | Pheromone evaporation rate |
| H | Q | number | Pheromone deposit constant |
| I | Max time | integer | Number of iterations (ACO time steps) |
| J | Time | output | Iteration at which the best tour was last improved |
| K | Best initial | output | Length of the initial best tour |
| L | Best | output | Length of the best tour found |
| M | Improvement (%) | output | `(Best initial − Best) / Best initial × 100` |

## ACO Parameters

| Parameter | Effect |
| --------- | ------ |
| α | Higher values make ants follow existing pheromone trails more strongly |
| β | Higher values make ants favour shorter edges (greedy behaviour) |
| ρ | Higher values evaporate pheromone faster, forgetting old trails |
| Q | Scales the pheromone deposited by each ant |
| Ants | More ants explore more tours per iteration at higher cost |
| Max time | Number of iterations before the search stops |

## Examples & Results

- [`examples/sample-10.tsp`](examples/sample-10.tsp) — a tiny 10-city TSPLIB instance for smoke tests.
- [`examples/experiments-template.csv`](examples/experiments-template.csv) — the experiment sheet layout, ready to paste into Excel (header on row 5, data from row 6).
- [`results/`](results/README.md) — example result sheet and chart (illustrative numbers). Generate your own chart with `python tools/plot_results.py results.csv chart.svg` (standard library only).

![Improvement per experiment](results/sample-improvement.svg)

## Documentation

- [Usage guide](docs/usage.md) — build, prepare the sheet, run, chart, known limitations
- [Experiment cases](docs/experiment-cases.md) — suggested parameter studies and how to read results
- [Architecture](docs/architecture.md) — components and algorithm summary

## Project Structure

```
Experimenter.sln
Experimenter/                     # WPF application
├── MainWindow.xaml(.cs)          # Drag-and-drop UI and Excel read/write logic
├── Ant_Colony_Optim.cs           # Base ACO implementation
├── Ant_Colony_Optim_TSP.cs       # ACO solver used by the UI (TSPLIB instances)
├── Dynamic_Ant_Colony_Optim.cs   # Dynamic ACO variant
├── ParseJson.cs                  # Helper for parsing distance values from JSON
└── Properties/                   # Assembly info and settings
docs/                             # Usage, experiment cases, architecture
examples/                         # Sample instance and experiment sheet
results/                          # Example results and chart
tools/plot_results.py             # CSV -> SVG chart
```

To switch solver variants, change the solver instantiated in `ReadFile` in `MainWindow.xaml.cs`.

## Contributing

1. Fork the project
2. Create a feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a pull request

## License

Distributed under the MIT License. See [`LICENSE`](LICENSE) for details.

## Acknowledgements

- [MSDN Magazine](https://msdn.microsoft.com/en-us/magazine/) — original ACO article and implementation
- [TSPLIB](http://comopt.ifi.uni-heidelberg.de/software/TSPLIB95/) — benchmark TSP instances


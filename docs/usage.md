# Usage Guide

## 1. Build

1. Open `Experimenter.sln` in Visual Studio (2013+), target .NET Framework 4.5.
2. The project references `TspLibNet.dll` and the HeuristicLab TSPLIB assembly through `HintPath` entries in `Experimenter/Experimenter.csproj`. Those paths were recorded on the original author's machine; if the build cannot find them, re-point the references to the copies in `Experimenter/bin/Debug/`.
3. Build and run. Microsoft Excel must be installed (the app drives it through COM).

## 2. Prepare the experiment sheet

The application reads **worksheet 1** of an Excel file. Rows 1–5 are free for titles and notes; experiments start at row 6. Use [`examples/experiments-template.csv`](../examples/experiments-template.csv) as a starting point: paste it into a new workbook so that the header lands on row 5 and the first experiment on row 6, then save as `.xlsx`.

| Column | Meaning |
| ------ | ------- |
| A | Experiment label (the list ends at the first empty cell, max. 94 rows) |
| B | Path to the TSPLIB `.tsp` file |
| C | Number of cities (must equal `DIMENSION` of the instance) |
| D | Number of ants |
| E–H | α, β, ρ, Q |
| I | Maximum number of iterations |
| J–M | Filled in by the app (see below) |

## 3. Run

1. Start the app.
2. Drag the workbook onto the window.
3. Wait for the progress bar to finish; the workbook is saved and Excel is closed automatically.

Output columns:

| Column | Value |
| ------ | ----- |
| J | Iteration at which the best tour was last improved |
| K | Length of the best tour among the random initial trails |
| L | Length of the best tour found |
| M | Improvement: `(K − L) / K × 100` |

## 4. Chart the results

Export the result sheet to CSV (header: `experiment,instance,cities,ants,alpha,beta,rho,Q,max_time,time,best_initial,best,improvement_pct`) and run:

```sh
python tools/plot_results.py results/sample-results.csv results/sample-improvement.svg
```

The script only needs the Python standard library. See [`results/`](../results/README.md).

## Known limitations

- Instances are read by a simple parser that supports `NODE_COORD_SECTION` with `EUC_2D`-style coordinates. Decimal points are converted to commas, so non-integer coordinates assume a culture with a decimal comma; integer coordinates work everywhere.
- The random generator is seeded with a fixed value, so a given row is reproducible.
- Excel and the UI run on the same thread, so the window may appear unresponsive on long runs.

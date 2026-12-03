# Results

| File | Description |
| ---- | ----------- |
| `sample-results.csv` | Example of an exported result sheet (**illustrative numbers**, not a measured run) |
| `sample-improvement.svg` | Chart generated from the CSV above |

![Improvement per experiment](sample-improvement.svg)

Put your own exported sheets here (for example `results/my-run.csv`) and chart them with:

```sh
python tools/plot_results.py results/my-run.csv results/my-run.svg
```

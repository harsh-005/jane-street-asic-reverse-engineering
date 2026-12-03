# Jane Street ASIC Reverse Engineering

An in-progress personal project exploring how to recover digital logic from an unlabeled GDSII layout. The target is [Jane Street's 2026 ASIC reverse-engineering puzzle](https://blog.janestreet.com/can-you-reverse-engineer-an-asic/). The organizer hosts the [challenge and warm-up files](https://github.com/janestreet/asic-puzzle-2026).

## Run the starter

Requires Python 3.10 or newer. There are no third-party dependencies.

```sh
python trace_summary.py warmup_trace.csv
```

The tool reports sampled transitions and rising edges for each signal. The included CSV is an original, synthetic example to check the tool.

| Path | Purpose |
| --- | --- |
| `workflow.md` | Investigation plan and validation criteria |
| `trace_summary.py` | Inspect sampled digital waveforms exported as CSV |
| `warmup_trace.csv` | Small synthetic trace for a smoke test |

## Status

The CSV tool is implemented. GDSII inspection, netlist recovery, and comparison against the official waveform are pending.
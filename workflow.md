# Investigation workflow

1. Open the official warm-up GDSII in KLayout. Compare visible cells and interconnect with the supplied gate-level Verilog.
2. Recover some connections from the warm-up layout and check them against the reference netlist. Record which cells and nets were checked.
3. Apply the workflow to the puzzle layout and use simulation to check the recovered logic against the supplied waveform.

Record the input trace, signals compared, checked cycles, and any mismatches. Use the CSV tool to summarize signal transitions during debugging.
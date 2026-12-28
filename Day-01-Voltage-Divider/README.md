# Day 01 · Voltage Divider Engineering Calculator

[← Project index](../README.md) · [Python source](main.py) · [Verification](#verification) · [Day 02 →](../Day-02-Serial-Command-Console/)

I built a Python command-line calculator to check the output voltage of an unloaded DC divider and compare each resistor’s power dissipation with its own rating.

![Unloaded 12 V divider with 100 Ω and 200 Ω resistors. Output is 8 V and total dissipation is 480 mW.](../docs/divider.svg)

**Why check both ratings?** In the [worked example](#worked-example), R2 dissipates twice as much power as R1, yet R1 is closer to its limit.

## Run the calculator

Open a terminal in this folder and run the following command with Python 3. The program uses only the standard library.

```bash
python main.py
```

Enter the five numbers below one at a time, without unit symbols. Use a decimal point for fractional values.

| Input | Example | Accepted range |
| --- | ---: | --- |
| Supply voltage (V) | 12 | Zero or positive |
| R1, from supply to output (Ω) | 100 | Positive |
| R2, from output to ground (Ω) | 200 | Positive |
| R1 rated power (W) | 0.25 | Positive |
| R2 rated power (W) | 1 | Positive |

The calculator asks again for an invalid field. Enter `Y` for another calculation or `N` to exit. Lowercase letters and surrounding spaces work too.

## Worked example

Both resistors carry the same current of 12 V / 300 Ω = **0.04 A**. The voltage across R2 is **8 V**, measured relative to ground.

| Component | Voltage drop | Dissipation | Rated power | Utilization | Status |
| --- | ---: | ---: | ---: | ---: | --- |
| R1 | 4 V | 0.16 W | 0.25 W | 64% | CAUTION |
| R2 | 8 V | 0.32 W | 1 W | 32% | NORMAL |

R2 dissipates twice as much power as R1 but uses a smaller share of its rating. The total dissipation is 0.48 W, matching the source power of 12 V × 0.04 A.

[View the recorded terminal session](example.txt) · [Inspect the implementation](main.py)

## Calculation model

- Series current is $I = V_{in}/(R_1 + R_2)$.
- Output voltage is $V_{out} = V_{in}R_2/(R_1 + R_2)$.
- Each resistor dissipates $P_i = I V_i$, where $V_i = I R_i$.
- Utilization is the dissipated power divided by the rated power, expressed as a percentage.

The status thresholds are project conventions. Below 50% is **NORMAL**, 50% to below 80% is **CAUTION**, 80% to below 100% is **WARNING**, and 100% or higher is **OVERLOAD**.

## Verification

All seven cases passed for output voltage and both status labels. Each pair lists R1 first.

| Case | Supply (V) | Resistance (Ω) | Ratings (W) | Output (V) | R1 / R2 status |
| --- | ---: | --- | --- | ---: | --- |
| 01 | 12 | 2000 / 4000 | 0.25 / 0.25 | 8 | NORMAL / NORMAL |
| 02 | 12 | 100 / 200 | 0.25 / 0.25 | 8 | CAUTION / OVERLOAD |
| 03 | 12 | 200 / 200 | 0.20 / 0.20 | 6 | WARNING / WARNING |
| 04 | 10 | 100 / 100 | 0.25 / 0.25 | 5 | OVERLOAD / OVERLOAD |
| 05 | 12 | 100 / 200 | 0.25 / 1.00 | 8 | CAUTION / NORMAL |
| 06 | 0 | 100 / 200 | 0.25 / 0.25 | 0 | NORMAL / NORMAL |
| 07 | 10 | 100 / 100 | 0.50 / 0.50 | 5 | CAUTION / CAUTION |

A separate session rejected text, blank input, negative values, disallowed zeros, NaN, infinity and an invalid repeat choice. It then accepted a second calculation and exited on a lowercase response with spaces.

## What I learned

An early version used R1’s rating for both resistors. Equal ratings hid the bug. In cases 02 and 05, I changed only R2’s rating. Its dissipation stayed at 0.32 W while its utilization dropped from 128% to 32%. This gave me a simple way to check that each function call used the right argument.

## Scope

The model assumes an ideal DC source, fixed resistances and no load at the output. It does not account for component tolerances, temperature derating or the input impedance of a connected instrument. Python may display extra digits for some decimal results.

![57 Days of Engineering by Azhar Ramadhan at POLBAN — instrumentation, control and robotics](docs/engineering.svg)

**[Project index](#project-index) · [Latest project](Day-02-Serial-Command-Console/) · [Test results](Day-02-Serial-Command-Console/test-results.md)**

I’m Azhar Ramadhan, a D4 Electronics Engineering student at Politeknik Negeri Bandung. I’m building 57 small projects to practice troubleshooting, from checking a resistor rating to tracing what a controller receives over a serial connection.

## Project index

**2 of 57 projects published** · Each project includes setup instructions, a worked example and verification notes.

| Day | Project | Source | Evidence |
| :-- | :-- | :-- | :-- |
| 01 | [Voltage Divider Engineering Calculator](Day-01-Voltage-Divider/) | [Python](Day-01-Voltage-Divider/main.py) | [7 test cases](Day-01-Voltage-Divider/README.md#verification) · [Terminal run](Day-01-Voltage-Divider/example.txt) |
| 02 | [Arduino Serial Command Console](Day-02-Serial-Command-Console/) | [Arduino C++](Day-02-Serial-Command-Console/SerialCommandConsole.ino) | [10 local checks](Day-02-Serial-Command-Console/test-results.md) |

## What the tests revealed

### 01 · Same voltage, 20 times the power

Both dividers produced **8 V** from a 12 V supply with no load. Scaling both resistors down by a factor of 20 preserved the voltage ratio and increased the current by the same factor.

| R1 / R2 | Current | Total power | R2 at a 0.25 W rating |
| :-- | --: | --: | --: |
| 2 kΩ / 4 kΩ | 2 mA | 24 mW | 6.4% |
| 100 Ω / 200 Ω | 40 mA | 480 mW | **128%** |

[See how unequal ratings exposed a bug →](Day-01-Voltage-Divider/README.md#what-i-learned)

### 02 · Can the console recover after an invalid command?

The parser echoed each line, rejected an unknown command and accepted the next valid command without a reset.

```text
Received  : AZHAR
ERROR: Unknown Command
Received  : PING
PONG
```

A local C++ test harness checked the parser. In Wokwi, I tested the serial echo separately.

[Explore the UART timing diagram →](Day-02-Serial-Command-Console/README.md#uart-timing)

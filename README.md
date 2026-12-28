# 57 Days of Engineering
**Azhar Ramadhan · Electronics Engineering · Politeknik Negeri Bandung**

I’m building a small project each day to practice instrumentation, automation and control. Each entry includes the source code, a reproducible example and a note on what I learned from testing.

| Day | Project | Tools | Engineering question |
| --- | --- | --- | --- |
| 01 | [Voltage Divider Engineering Calculator](Day-01-Voltage-Divider/) | Python 3 | Can two dividers give the same output voltage while dissipating very different amounts of power? |
| 02 | [Arduino Serial Command Console](Day-02-Serial-Command-Console/) | Arduino C++ | How can a controller accept mixed-case commands and recover from invalid input? |

## Day 01 highlight

At 12 V, both a 2 kΩ / 4 kΩ pair and a 100 Ω / 200 Ω pair produce 8 V with no load. The second pair draws **20 times the current** and dissipates **480 mW instead of 24 mW**. That difference matters when choosing resistor ratings.

[Read the test results](Day-01-Voltage-Divider/README.md) · [View the code](Day-01-Voltage-Divider/main.py) · [See a terminal run](Day-01-Voltage-Divider/example.txt)

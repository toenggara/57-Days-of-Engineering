# Day 02 · Serial console verification

[Project overview](README.md) · [Source](SerialCommandConsole.ino)

**10/10 behavioral checks passed** in a local C++11 harness. The harness called the sketch's setup and loop using a simulated serial buffer and string operations. It checked startup at 9600 baud, queued ten LF-terminated lines in order, and compared the echo and reply for each. A final empty-buffer call emitted no output.

| ID | Input before LF | Observed reply after echo | Result |
| --- | --- | --- | --- |
| 01 | `PING` | `PONG` | Pass |
| 02 | `STATUS` | `System Online` | Pass |
| 03 | `HELP` | Full list shown below | Pass |
| 04 | `ping` | `PONG` | Pass |
| 05 | `PiNg` | `PONG` | Pass |
| 06 | Two spaces + `PING` + two spaces | `PONG` | Pass |
| 07 | `AZHAR` | `ERROR: Unknown Command` | Pass |
| 08 | `12345` | `ERROR: Unknown Command` | Pass |
| 09 | Empty line | `ERROR: Empty command` | Pass |
| 10 | `PING` after errors | `PONG` | Pass |

### HELP response

```text
COMMAND LIST
1. PING
2.STATUS
3.HELP
```

The comparison uses the submitted sketch's capitalization and spacing. The earlier echo stage was exercised in Wokwi. This table covers local logic only. Arduino compilation, hardware timing, timeout behavior and the complete Wokwi session remain unverified.

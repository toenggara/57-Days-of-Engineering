# Day 02 · Arduino Serial Command Console

[57 Days of Engineering](../README.md) / Azhar Ramadhan

This Arduino Uno sketch reads one command per line at **9600 baud, 8N1**. It echoes the input before trimming whitespace and converting letters to uppercase. The echo helps distinguish what arrived from what the parser recognized.

[Sketch](SerialCommandConsole.ino) · [Test results](test-results.md)

## Try it

1. In a new Wokwi Arduino Uno project, paste the sketch into the editor. For Arduino IDE, open it in a folder named `SerialCommandConsole` and select the Uno board.
2. Start the simulation or upload the sketch. Use the serial monitor at 9600 baud with newline (LF) enabled.
3. Send `ping`, `STATUS` and `HELP` on separate lines. Send `AZHAR` followed by `PING` to check recovery.

### Example after startup

```text
Received  : ping
PONG
Received  : STATUS
System Online
Received  : AZHAR
ERROR: Unknown Command
Received  : PING
PONG
```

## How it works

```mermaid
flowchart TD
    A[Check receive buffer] --> B{Bytes available?}
    B -->|No| A
    B -->|Yes| C[Read until LF or timeout]
    C --> D[Echo original input]
    D --> E[Trim and uppercase]
    E --> F{Recognized command?}
    F -->|Yes| G[Send command response]
    F -->|No| H[Report empty or unknown input]
    G --> A
    H --> A
```

## Debugging notes

A stray semicolon after the availability check made the receive block run even with an empty buffer. Removing it restored conditional execution. The delimiter must be the character `'\n'`. A trailing carriage return from CRLF is removed by `trim()`.

At 9600 baud, the five bytes of `PING\n` take about **5.21 ms** on an ideal 8N1 link (50 bits). This excludes the echo, reply and processing time. A missing newline can make `readStringUntil()` wait for a timeout and return a partial line. This exercise assumes short commands.

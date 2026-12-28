# Day 02 · Arduino Serial Command Console

[← Day 01](../Day-01-Voltage-Divider/) · [Project index](../README.md) · [Arduino sketch](SerialCommandConsole.ino) · [Test results](test-results.md)

This Arduino Uno sketch reads one command per line at **9600 baud, 8N1**. It echoes the input before trimming whitespace and converting letters to uppercase. The echo helps distinguish what arrived from what the parser recognized.

| Command | Reply after echo |
| :-- | :-- |
| `PING` | `PONG` |
| `STATUS` | `System Online` |
| `HELP` | [List of supported commands](test-results.md#help-response) |
| Blank or whitespace only | `ERROR: Empty command` |
| Any other command | `ERROR: Unknown Command` |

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

## UART timing

![UART frame for P, hexadecimal 0x50, with start bit 0, data bits 00001010 in transmission order and stop bit 1.](../docs/uart.svg)

The first character of `PING` is `P` (0x50). UART sends the least significant bit first. The diagram shows one ideal frame with one start bit, eight data bits, no parity and one stop bit.

At 9600 baud, each bit takes about **104 µs**. The five bytes in `PING\n` take 50 bit periods, or **5.21 ms**, before accounting for processing, echo and reply.

<details>
<summary>Follow a command through the parser</summary>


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

</details>

## Debugging notes

A stray semicolon after the availability check made the receive block run even with an empty buffer. Removing it restored conditional execution. The delimiter must be the character `'\n'`. A trailing carriage return from CRLF is removed by `trim()`.

A missing newline can make `readStringUntil()` wait for a timeout and return a partial line. This exercise assumes short commands.

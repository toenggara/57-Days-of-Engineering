void setup() {
  Serial.begin(9600);
  Serial.println("=======================================");
  Serial.println("ARDUINO SERIAL COMMAND CONSOLE");
  Serial.println("=======================================");
  Serial.println("\nDeveloper : Azhar Ramadhan");
  Serial.println("Project   : Day 02 - 57 Days of Engineering");
  Serial.println("Baud Rate : 9600");
  Serial.println("=======================================");
  Serial.println("[BOOT] Initializing System...");
  Serial.println("Serial Communication initialized ");
  Serial.println("\nWaiting for Command...");
}

void processCommand(String command) {
  command.trim();
  command.toUpperCase();

  if (command.length() == 0) {
    Serial.println("ERROR: Empty command");
  } else if (command == "PING") {
    Serial.println("PONG");
  } else if (command == "STATUS") {
    Serial.println("System Online");
  } else if (command == "HELP") {
    Serial.println("COMMAND LIST\n1. PING\n2.STATUS\n3.HELP");
  } else {
    Serial.println("ERROR: Unknown Command");
  }

  return;
}

void loop() {
  if (Serial.available() > 0) {
    String command = Serial.readStringUntil('\n');
    Serial.print("Received  : ");
    Serial.println(command);
    processCommand(command);
  }
}

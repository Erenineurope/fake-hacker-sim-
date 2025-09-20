import time
import random
import sys

def slow_print(text, delay=0.05):
    for char in text:
        sys.stdout.write(char)
        sys.stdout.flush()
        time.sleep(delay)
    print()

# Fake hacker style banner
slow_print("Initializing system breach...\n", 0.08)
slow_print("Accessing mainframe...\n", 0.06)

targets = ["AI-Core", "QuantumDB", "NeuralNet-Alpha", "Eayten-EA", "CryptoVault"]
for t in targets:
    slow_print(f"Bypassing security layer: {t}...", 0.03)
    time.sleep(random.uniform(0.3, 0.8))
    slow_print(f"[OK] {t} breached!\n", 0.05)

slow_print("Extracting data packets...", 0.05)
for i in range(1, 11):
    slow_print(f"Packet {i}/10: 0x{random.randint(1000,9999):X}{random.randint(1000,9999):X}", 0.02)
    time.sleep(0.2)

slow_print("\nConnection secure. Operation complete ", 0.08)

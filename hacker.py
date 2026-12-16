import random
import string
import time

def type_out(text, delay=0.03):
    for char in text:
        print(char, end="", flush=True)
        time.sleep(delay)
    print()

def generate_password(length=16):
        chars = string.ascii_letters + string.digits + "!@#$%^&*()-+"
        return ''.join(random.choice(chars) for _ in range(length))

type_out("[SYSTEM] Booting neural bypass...", 0.02)
time.sleep(0.5)
type_out("[SYSTEM] Bypassing firewall node 01... ACCESS GRANTED", 0.02)
time.sleep(0.3)
type_out("[SYSTEM] Bypassing firewall node 02... ACCESS GRANTED", 0.02)
time.sleep(0.3)
type_out("[SYSTEM] Decrypting mainframe key...", 0.02)
time.sleep(0.6)

print("\n" + "-" * 45)
target = input("\nEnter a target name to lock this password to: ")
final_key = generate_password(20)

with open("vault.txt", "w") as file:
            file.write(f"Target: {target}\nPassword: {final_key}\n\n")

type_out(f"\n[LOCKED] Master key for {target} has been generated and stored in vault.txt", 0.02)
type_out(f"[KEY] {final_key}", 0.05)
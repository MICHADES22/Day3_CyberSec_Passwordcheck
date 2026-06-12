import re
import math

password = input("Enter Password: ")

strength = 0

if len(password) >= 8:
    strength += 1
    print("[+] Minimum length verified")
else:
    print("[-] Password too short")

if re.search(r"[A-Z]", password):
    strength += 1
    print("[+] Uppercase letter detected")

if re.search(r"[a-z]", password):
    strength += 1
    print("[+] Lowercase letter detected")

if re.search(r"[0-9]", password):
    strength += 1
    print("[+] Number detected")

if re.search(r"[!@#$%^&*(),.?\":{}|<>]", password):
    strength += 1
    print("[+] Special character detected")

pool_size = 0

if re.search(r"[a-z]", password):
    pool_size += 26

if re.search(r"[A-Z]", password):
    pool_size += 26

if re.search(r"[0-9]", password):
    pool_size += 10

if re.search(r"[^a-zA-Z0-9]", password):
    pool_size += 32

entropy = len(password) * math.log2(pool_size) if pool_size else 0

print("\nPassword Entropy:", round(entropy, 2), "bits", end=" ")

if entropy < 28:
    print("(very weak)")
elif entropy < 36:
    print("(weak)")
elif entropy < 60:
    print("(reasonable)")
elif entropy < 128:
    print("(strong)")
else:
    print("(very strong)")

print("Password Strength:", end=" ")

if strength == 5:
    print("STRONG")
elif strength >= 3:
    print("MEDIUM")
else:
    print("WEAK")

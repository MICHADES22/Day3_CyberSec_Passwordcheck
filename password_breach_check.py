import re
import hashlib
import urllib.request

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

# --- Breached password check (Have I Been Pwned API) ---
# For privacy, the password itself is never sent anywhere.
# 1. Hash the password with SHA-1
sha1 = hashlib.sha1(password.encode()).hexdigest().upper()

# 2. Send only the FIRST 5 characters of the hash to the API
prefix = sha1[:5]
suffix = sha1[5:]

try:
    url = "https://api.pwnedpasswords.com/range/" + prefix
    response = urllib.request.urlopen(url).read().decode()

    # 3. The API returns every leaked hash starting with that prefix.
    #    We check locally if the rest of our hash is in the list.
    breach_count = 0
    for line in response.splitlines():
        leaked_suffix, count = line.split(":")
        if leaked_suffix == suffix:
            breach_count = int(count)
            break

    if breach_count > 0:
        print(f"[-] Found in {breach_count} data breaches! Do NOT use this password")
    else:
        print("[+] Not found in any known data breach")
except OSError:
    print("[!] Could not reach the breach database (no internet?)")

print("\nPassword Strength:", end=" ")

if strength == 5:
    print("STRONG")
elif strength >= 3:
    print("MEDIUM")
else:
    print("WEAK")

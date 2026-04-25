import subprocess

print("=== KaliGuard Basic Scanner ===")
target = input("Enter Target IP: ")

print("\nScanning target... Please wait...\n")

# Run Nmap Scan
result = subprocess.getoutput(f"nmap -sV {target}")

print("\n--- Scan Results ---")
print(result)

# Basic Risk Calculation
risk = 0

if "21/tcp open" in result:
    risk += 3
if "23/tcp open" in result:
    risk += 5
if "80/tcp open" in result:
    risk += 2
if "443/tcp open" in result:
    risk += 1

print("\n--- Risk Assessment ---")
print("Total Risk Score:", risk)

if risk <= 3:
    print("Risk Level: LOW")
elif risk <= 7:
    print("Risk Level: MEDIUM")
else:
    print("Risk Level: HIGH")
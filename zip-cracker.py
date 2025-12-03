with open("numbers.txt", "w") as file:
    for number in range(100, 10000001):
        file.write(f"{number}\n")

import pyzipper
import os

def get_file_input(prompt):
    """Prompt the user until a valid file path is given."""
    while True:
        path = input(prompt)
        if os.path.isfile(path):
            return path
        else:
            print(f"[!] File not found: {path}")

def crack_zip(zip_path, wordlist_path):
    print(f"[*] Attempting to crack: {zip_path}")

    with pyzipper.AESZipFile(zip_path) as zf:
        with open(wordlist_path, 'r', encoding='utf-8', errors='ignore') as f:
            for i, line in enumerate(f, 1):
                password = line.strip()
                try:
                    zf.extractall(pwd=password.encode('utf-8'))
                    print(f"[✓] Password found: {password}")
                    return
                except:
                    if i % 100 == 0:
                        print(f"[*] Tried {i} passwords...")
    
    print("[✗] Password not found in wordlist.")

# --- Main ---
if __name__ == "__main__":
    print("=== ZIP Password Cracker ===\n")
    zip_path = get_file_input("Enter path to ZIP file: ")
    wordlist_path = get_file_input("Enter path to wordlist file: ")

    crack_zip(zip_path, wordlist_path)

from cryptography.fernet import Fernet
import base64
import hashlib
import os

# Generate a Fernet key from master password (key derivation)
def generate_key(master_pwd):
    hash = hashlib.sha256(master_pwd.encode()).digest()  # 32-byte key
    return base64.urlsafe_b64encode(hash)  # Fernet requires base64 encoded key

# Function to view stored passwords
def view():
    try:
        with open("password.txt", "r") as f:
            for line in f.readlines():
                data = line.rstrip()
                user, passw = data.split("|")
                print("User:", user, ", Password:", fer.decrypt(passw.encode()).decode())
    except FileNotFoundError:
        print("No saved passwords yet.")
    except Exception as e:
        print("Error reading passwords:", str(e))

# Function to add a new password
def add():
    name = input("What is the name of the account? ")
    pwd = input("Password: ")
    with open("password.txt", "a") as f:
        f.write(name + "|" + fer.encrypt(pwd.encode()).decode() + "\n")

# Main program
master_pwd = input("Enter your master password: ")
key = generate_key(master_pwd)  # Derive the key
fer = Fernet(key)

while True:
    mode = input("Would you like to add or view passwords? (add/view), press 'q' to quit: ").lower()
    if mode == "q":
        break
    elif mode == "view":
        view()
    elif mode == "add":
        add()
    else:
        print("Invalid mode. Please type 'add', 'view', or 'q'.")



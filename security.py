
import os
import base64
import hashlib
import json
from getpass import getpass

from cryptography.fernet import Fernet, InvalidToken
from storage import load_data


CONFIG_FILE = "data/config.json"
VAULT_FILE = "data/vault.json"


def generate_key(master_password, salt):
    key = hashlib.pbkdf2_hmac(
        "sha256",
        master_password.encode(),
        salt,
        600000
    )

    return base64.urlsafe_b64encode(key)


def create_master_password():
    if os.path.exists(CONFIG_FILE):
        print("A master password already exists!")
        return

    master_password = getpass("Create master password: ")
    confirm_password = getpass("Confirm master password: ")

    if not master_password:
        print("Master password cannot be empty!")
        return

    if master_password != confirm_password:
        print("Passwords do not match!")
        return

    salt = os.urandom(16)
    key = generate_key(master_password, salt)

    config = {
        "salt": base64.b64encode(salt).decode(),
        "verification": Fernet(key).encrypt(
            b"password-manager"
        ).decode()
    }

    os.makedirs("data", exist_ok=True)

    with open(CONFIG_FILE, "w") as file:
        json.dump(config, file)

    print("Master password created successfully!")


def unlock_vault():
    if not os.path.exists(CONFIG_FILE):
        print("No master password found. Create one first.")
        return None

    try:
        with open(CONFIG_FILE, "r") as file:
            config = json.load(file)

        master_password = getpass("Enter master password: ")

        salt = base64.b64decode(config["salt"])
        key = generate_key(master_password, salt)

        cipher = Fernet(key)

        cipher.decrypt(config["verification"].encode())

        print("Vault unlocked successfully!")
        return cipher

    except InvalidToken:
        print("Incorrect master password!")
        return None

    except (OSError, ValueError, KeyError, TypeError):
        print("Unable to read master password configuration!")
        return None


def change_master_password(cipher):
    current_password = getpass("Enter current master password: ")

    try:
        with open(CONFIG_FILE, "r") as file:
            config = json.load(file)

        old_salt = base64.b64decode(config["salt"])
        old_key = generate_key(current_password, old_salt)

        Fernet(old_key).decrypt(
            config["verification"].encode()
        )

        records = load_data(cipher)

    except InvalidToken:
        print("Incorrect current master password!")
        return None

    except (OSError, ValueError, KeyError, TypeError):
        print("Unable to verify or read vault data!")
        return None

    new_password = getpass("Enter new master password: ")
    confirm_password = getpass("Confirm new master password: ")

    if not new_password:
        print("Master password cannot be empty!")
        return None

    if new_password != confirm_password:
        print("Passwords do not match!")
        return None

    if new_password == current_password:
        print("New password must be different!")
        return None

    new_salt = os.urandom(16)
    new_key = generate_key(new_password, new_salt)
    new_cipher = Fernet(new_key)

    new_config = {
        "salt": base64.b64encode(new_salt).decode(),
        "verification": new_cipher.encrypt(
            b"password-manager"
        ).decode()
    }

    vault_temp = VAULT_FILE + ".tmp"
    config_temp = CONFIG_FILE + ".tmp"

    old_vault = None

    if os.path.exists(VAULT_FILE):
        with open(VAULT_FILE, "rb") as file:
            old_vault = file.read()

    with open(CONFIG_FILE, "rb") as file:
        old_config = file.read()

    try:
        # Encrypt credentials with the new key
        encrypted_vault = new_cipher.encrypt(
            json.dumps(records).encode()
        )

        # Prepare temporary files
        if records:
            with open(vault_temp, "wb") as file:
                file.write(encrypted_vault)

        with open(config_temp, "w") as file:
            json.dump(new_config, file)

        # Replace vault and configuration
        if records:
            os.replace(vault_temp, VAULT_FILE)

        elif os.path.exists(VAULT_FILE):
            os.remove(VAULT_FILE)

        os.replace(config_temp, CONFIG_FILE)

        print("Master password changed successfully!")
        return new_cipher

    except Exception as error:
        # Attempt to restore original files
        try:
            if old_vault is not None:
                with open(VAULT_FILE, "wb") as file:
                    file.write(old_vault)
            elif os.path.exists(VAULT_FILE):
                os.remove(VAULT_FILE)

            with open(CONFIG_FILE, "wb") as file:
                file.write(old_config)

        except OSError:
            print("WARNING: Recovery failed. Preserve your backup files!")

        print("Unable to change master password:", error)
        return None

    finally:
        for path in (vault_temp, config_temp):
            if os.path.exists(path):
                os.remove(path)

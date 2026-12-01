
import json
import os


VAULT_FILE = "data/vault.json"


def save_data(cipher, records):
    os.makedirs("data", exist_ok=True)

    encrypted_data = cipher.encrypt(
        json.dumps(records).encode()
    )

    temp_file = VAULT_FILE + ".tmp"

    try:
        with open(temp_file, "wb") as file:
            file.write(encrypted_data)

        os.replace(temp_file, VAULT_FILE)

    finally:
        if os.path.exists(temp_file):
            os.remove(temp_file)


def load_data(cipher):
    if not os.path.exists(VAULT_FILE):
        return []

    with open(VAULT_FILE, "rb") as file:
        encrypted_data = file.read()

    decrypted_data = cipher.decrypt(encrypted_data)

    return json.loads(decrypted_data.decode())

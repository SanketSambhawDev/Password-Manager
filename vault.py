
import secrets
import string
from getpass import getpass

from storage import save_data, load_data


def add_credential(cipher):
    records = load_data(cipher)

    website = input("Website/App: ").strip()
    username = input("Username/Email: ").strip()
    password = getpass("Password: ")

    if not website or not username or not password:
        print("All fields are required!")
        return

    record = {
        "website": website,
        "username": username,
        "password": password
    }

    records.append(record)
    save_data(cipher, records)

    print("Credential saved successfully!")


def view_credentials(cipher):
    records = load_data(cipher)

    if not records:
        print("No credentials saved yet.")
        return

    for index, record in enumerate(records, start=1):
        print(f"\n{index}. Website: {record['website']}")
        print(f"   Username: {record['username']}")
        print(f"   Password: {record['password']}")


def search_credentials(cipher):
    records = load_data(cipher)

    search = input("Enter website to search: ").strip().lower()

    if not search:
        print("Search cannot be empty!")
        return

    found = False

    for record in records:
        if search in record["website"].lower():
            print(f"\nWebsite: {record['website']}")
            print(f"Username: {record['username']}")
            print(f"Password: {record['password']}")
            found = True

    if not found:
        print("No matching credentials found.")


def update_credential(cipher):
    records = load_data(cipher)

    website = input("Enter website to update: ").strip().lower()

    for record in records:
        if record["website"].lower() == website:
            new_username = input("New username: ").strip()
            new_password = getpass("New password: ")

            if not new_username or not new_password:
                print("Fields cannot be empty!")
                return

            record["username"] = new_username
            record["password"] = new_password

            save_data(cipher, records)
            print("Credential updated successfully!")
            return

    print("Website not found.")


def delete_credential(cipher):
    records = load_data(cipher)

    website = input("Enter website to delete: ").strip().lower()

    for index, record in enumerate(records):
        if record["website"].lower() == website:
            records.pop(index)
            save_data(cipher, records)
            print("Credential deleted successfully!")
            return

    print("Website not found.")


def generate_password():
    characters = (
        string.ascii_lowercase
        + string.ascii_uppercase
        + string.digits
        + string.punctuation
    )

    password = [
        secrets.choice(string.ascii_lowercase),
        secrets.choice(string.ascii_uppercase),
        secrets.choice(string.digits),
        secrets.choice(string.punctuation)
    ]

    password.extend(
        secrets.choice(characters) for _ in range(12)
    )

    secrets.SystemRandom().shuffle(password)

    print("Generated password:", "".join(password))

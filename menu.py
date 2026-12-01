
from security import (
    create_master_password,
    unlock_vault,
    change_master_password
)

from vault import (
    add_credential,
    view_credentials,
    search_credentials,
    update_credential,
    delete_credential,
    generate_password
)


def main():
    print("\n========== PASSWORD MANAGER ==========")
    print("1. Create Master Password")
    print("2. Unlock Vault")
    print("3. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        create_master_password()

    elif choice == "2":
        cipher = unlock_vault()

        if cipher is None:
            return

        while True:
            print("\n========== YOUR VAULT ==========")
            print("1. Add Credential")
            print("2. View Credentials")
            print("3. Search Credentials")
            print("4. Update Credential")
            print("5. Delete Credential")
            print("6. Generate Password")
            print("7. Lock Vault")
            print("8. Change Master Password")

            option = input("Enter choice: ")

            if option == "1":
                add_credential(cipher)

            elif option == "2":
                view_credentials(cipher)

            elif option == "3":
                search_credentials(cipher)

            elif option == "4":
                update_credential(cipher)

            elif option == "5":
                delete_credential(cipher)

            elif option == "6":
                generate_password()

            elif option == "7":
                print("Vault locked!")
                break

            elif option == "8":
                new_cipher = change_master_password(cipher)

                if new_cipher is not None:
                    cipher = new_cipher

            else:
                print("Invalid choice!")

    elif choice == "3":
        print("Goodbye!")

    else:
        print("Invalid choice!")


if __name__ == "__main__":
    main()

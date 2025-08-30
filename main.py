
from auth import verify_master_password
from encryption import double_encrypt, double_decrypt
from database import init_db, add_entry, get_all_entries, delete_entry
from clipboard import copy_to_clipboard
from session import Session

def main():
    init_db()
    if not verify_master_password():
        return

    master_password = input("Re-enter master password (for encryption): ")
    session = Session()
    session.start_session()  

    while session.is_session_active():
        print("\n1. Add Password\n2. View\n3. Copy\n4. Delete\n5. Exit")
        choice = input("Choose: ")
        session.update()  

        if choice == "1":
            service = input("Service: ")
            username = input("Username: ")
            password = input("Password: ")
            encrypted, key2 = double_encrypt(password, master_password)
            add_entry(service, username, encrypted, key2)

        elif choice == "2":
            for row in get_all_entries():
                print(f"{row[0]} - {row[1]} ({row[2]})")

        elif choice == "3":
            entry_id = int(input("Entry ID to copy: "))
            entries = get_all_entries()
            for row in entries:
                if row[0] == entry_id:
                    decrypted = double_decrypt(row[3], row[4], master_password)
                    copy_to_clipboard(decrypted)

        elif choice == "4":
            entry_id = int(input("Entry ID to delete: "))
            delete_entry(entry_id)

        elif choice == "5":
            print("Thank you")
            break
        else:
            print("Invalid option.")

    print("Session expired. Please login again.")

if __name__ == "__main__":
    main()

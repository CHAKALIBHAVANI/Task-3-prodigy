contacts = {}

def add_contact():
    name = input("Enter Name: ")
    phone = input("Enter Phone Number: ")
    email = input("Enter Email: ")

    contacts[name] = {
        "Phone": phone,
        "Email": email
    }

    print("✅ Contact Added Successfully!")

def view_contacts():
    if not contacts:
        print("No contacts found.")
        return

    print("\n--- Contact List ---")
    for name, details in contacts.items():
        print(f"Name: {name}")
        print(f"Phone: {details['Phone']}")
        print(f"Email: {details['Email']}")
        print("-" * 20)

def edit_contact():
    name = input("Enter contact name to edit: ")

    if name in contacts:
        phone = input("Enter New Phone Number: ")
        email = input("Enter New Email: ")

        contacts[name]["Phone"] = phone
        contacts[name]["Email"] = email

        print("✅ Contact Updated Successfully!")
    else:
        print("❌ Contact Not Found!")

def delete_contact():
    name = input("Enter contact name to delete: ")

    if name in contacts:
        del contacts[name]
        print("✅ Contact Deleted Successfully!")
    else:
        print("❌ Contact Not Found!")

while True:
    print("\n===== CONTACT MANAGEMENT SYSTEM =====")
    print("1. Add Contact")
    print("2. View Contacts")
    print("3. Edit Contact")
    print("4. Delete Contact")
    print("5. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_contact()

    elif choice == "2":
        view_contacts()

    elif choice == "3":
        edit_contact()

    elif choice == "4":
        delete_contact()

    elif choice == "5":
        print("Thank You!")
        break

    else:
        print("Invalid Choice! Try Again.")
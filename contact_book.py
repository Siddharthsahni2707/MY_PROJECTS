def add_contact():
    new_contact = {}
    name = input("Enter the name of the contact: ").strip()
    phone_no = int(input("Enter the phone number of the contact: "))
    email = input("Enter the email of the contact: ").strip()
    if phone_no < 0:
        print("Phone number cannot be negative.")
        return None
    elif len(str(phone_no)) != 10:
        print("Phone number must be 10 digits long.")
        return None
    else:
        new_contact["name"] = name
        details = (phone_no, email)
        new_contact["details"] = details
        print("Contact added successfully.")
    print("contact details:", new_contact)
    return new_contact

def save_contact():
    contact = add_contact()
    if contact is not None:
        with open("phonebook.txt", "a+") as file:
            file.write(str(contact) + "\n")
            print("Contact saved to phonebook.txt.")

def view_contacts():
    try:
        with open("phonebook.txt", "r") as file:
            contacts = file.readlines()
            print("Contacts:", contacts)
    except FileNotFoundError:
        print("No contacts found. The phonebook.txt file does not exist.")

def search_contact():
    search_contact = input("Enter the name of the contact to search: ").strip()
    try:
        with open("phonebook.txt", "r") as file:
            contacts = file.readlines()
            name_marker = "'name': " + repr(search_contact) + ","
            for contact in contacts:
                if name_marker.casefold() in contact.casefold():
                    print("Contact found:", contact)
                    return
            print("Contact not found.")
    except FileNotFoundError:
        print("No contacts found. The phonebook.txt file does not exist.")

def delete_contact():
    delete_contact = input("Enter the name of the contact to delete: ").strip()
    try:
        with open("phonebook.txt", "r") as file:
            contacts = file.readlines()
        name_marker = "'name': " + repr(delete_contact) + ","
        for contact in contacts:
            if name_marker.casefold() in contact.casefold():
                contacts.remove(contact)
                with open("phonebook.txt", "w") as file:
                    file.writelines(contacts)
                print("Contact deleted successfully.")
                return
        print("Contact not found.")
    except FileNotFoundError:
        print("No contacts found. The phonebook.txt file does not exist.")

while True:
    action = input("Choose an action: add, view, search, delete, or exit: ").strip().lower()
    if action == "add":
        save_contact()
    elif action == "view":
        view_contacts()
    elif action == "search":
        search_contact()
    elif action == "delete":
        delete_contact()
    elif action == "exit":
        print("Exiting the program.")
        break
    else:
        print("Invalid action. Please enter add, view, search, delete, or exit.")

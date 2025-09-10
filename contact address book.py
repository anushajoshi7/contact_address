contacts = []

def show_contacts():
    if not contacts:
        print("No contacts found.")
    else:
        print("Contact List:")
        for i, contact in enumerate(contacts, 1):
            print(f"{i}. Name: {contact['name']}, Phone: {contact['phone']}, Email: {contact['email']}")

def add_contact():
    name = input("Enter contact name: ")
    phone = input("Enter phone number: ")
    email = input("Enter email address: ")
    contacts.append({"name": name, "phone": phone, "email": email})
    print(f"Contact '{name}' added.")

def search_contacts():
    search_name = input("Enter name to search: ").lower()
    found = False
    for contact in contacts:
        if search_name in contact['name'].lower():
            print(f"Found: Name: {contact['name']}, Phone: {contact['phone']}, Email: {contact['email']}")
            found = True
    if not found:
        print("No contacts found with that name.")

while True:
    print("\n--- Contact Address Book ---")
    print("1. Show all contacts")
    print("2. Add new contact")
    print("3. Search contacts")
    print("4. Exit")

    choice = input("Choose an option (1-4): ")

    if choice == '1':
        show_contacts()
    elif choice == '2':
        add_contact()
    elif choice == '3':
        search_contacts()
    elif choice == '4':
        print("Goodbye!")
        break
    else:
        print("Invalid input, please enter a number between 1 and 4.")

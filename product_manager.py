class Contact:
    def __init__(self, name, phone, email=None):
        self.name = name
        self.phone = phone
        self.email = email

    def __str__(self):
        return f"Name: {self.name} | Phone: {self.phone} | Email: {self.email}"


contacts = []

def view_contacts():
    print("\n Kontaktlar ro'yxati:")

    if not contacts:
        print("Kontaktlar yo‘q.")
        return

    for i, contact in enumerate(contacts, start=1):
        print(f"{i}. {contact}")


def add_contact():
    print("\n Kontakt qo'shish:")
    name = input("Ism kiriting: ")
    phone = input("Telefon kiriting: ")
    email = input("Email (ixtiyoriy): ") or None

    contact = Contact(name, phone, email)
    contacts.append(contact)
    print(" Kontakt qo‘shildi!")


def delete_contact():
    view_contacts()
    if not contacts:
        return

    try:
        index = int(input("\n O‘chirish uchun raqam: ")) - 1
        removed = contacts.pop(index)
        print(f" {removed.name} o‘chirildi!")
    except:
        print(" Xato raqam!")


def update_contact():
    view_contacts()
    if not contacts:
        return

    try:
        index = int(input("\n Yangilash uchun raqam: ")) - 1
        contact = contacts[index]

        print("\n Bo'sh qoldirsang o‘zgarmaydi.")

        name = input("Yangi ism: ")
        phone = input("Yangi telefon: ")
        email = input("Yangi email: ")

        if name:
            contact.name = name
        if phone:
            contact.phone = phone
        if email:
            contact.email = email

        print(" Kontakt yangilandi!")

    except:
        print(" Xato!")


# ===== MENU =====

def main_menu():
    while True:
        print("""

1. View Contacts
2. Add Contact
3. Delete Contact
4. Update Contact
0. Exit
================================
""")
        choice = input("Tanlang: ")

        if choice == "0":
            print("\n Dastur tugadi!")
            break

        elif choice == "1":
            view_contacts()

        elif choice == "2":
            add_contact()

        elif choice == "3":
            delete_contact()

        elif choice == "4":
            update_contact()

        else:
            print(" Bunday buyruq yo‘q!")

main_menu()

class Contact:
    def __init__(self, name, phone):
        self.name = name
        self.phone = phone


class SMS:
    def __init__(self, receiver, text):
        self.receiver = receiver
        self.text = text


class Phone:
    def __init__(self, owner):
        self.owner = owner
        self.contacts = []
        self.messages = []


    def add_contact(self):
        name = input("\nIsm: ")
        phone = input("Telefon raqam: ")
        c = Contact(name, phone)
        self.contacts.append(c)
        print("Kontakt qo'shildi\n")

    def view_contacts(self):
        if not self.contacts:
            print("\n Kontaktlar mavjud emas\n")
            return

        print("\n---- Kontaktlar ----")
        for i, c in enumerate(self.contacts, 1):
            print(f"{i}. name: {c.name} | phone: {c.phone}")
        print("")

    def delete_contact(self):
        self.view_contacts()
        index = input("O'chirmoqchi bo‘lgan kontakt raqamini kiriting: ")

        if index == "":
            return

        try:
            index = int(index) - 1
            deleted = self.contacts.pop(index)
            print(f"{deleted.name} kontakt o‘chirildi!\n")
        except:
            print("Xato raqam kiritildi!\n")

    def edit_contact(self):
        self.view_contacts()
        index = input("Tahrirlamoqchi bo‘lgan kontakt raqamini kiriting : ")

        if index == "":
            return

        try:
            index = int(index) - 1
            contact = self.contacts[index]

            print(f"\n Hozirgi ma'lumotlar: name: {contact.name} | phone: {contact.phone}")

            new_name = input("Yangi ism : ")
            new_phone = input("Yangi raqam: ")

            if new_name:
                contact.name = new_name
            if new_phone:
                contact.phone = new_phone

            print("Kontakt yangilandi!\n")

        except:
            print("Xato raqam kiritildi\n")


    def send_sms(self):
        self.view_contacts()

        index = input("Sms yubormoqchi bo'lgan raqamni kiriting : ")

        if index == "":
            return

        try:
            index = int(index) - 1
            receiver = self.contacts[index].name

            text = input("SMS matni: ")
            sms = SMS(receiver, text)
            self.messages.append(sms)
            print("SMS yuborildi!\n")

        except:
            print("Bunday raqam yo'q\n")

    def view_sms(self):
        if not self.messages:
            print("\n SMSlar mavjud emas!\n")
            return

        print("\n---- Xabarlar ----")
        for i, m in enumerate(self.messages, 1):
            print(f"{i}. {m.receiver}: {m.text}")
        print("")

    def delete_sms(self):
        self.view_sms()

        index = input("O'chirmoqchi bo’lgan SMS raqamini kiriting : ")

        if index == "":
            return

        try:
            index = int(index) - 1
            deleted = self.messages.pop(index)
            print(f"{deleted.receiver} ga yuborilgan SMS o'chirildi!\n")
        except:
            print("Xato raqam kiritildi!\n")



def phone_manager(phone: Phone):
    while True:
        tanlov = input(
            "1. Kontakt qo'shish\n"
            "2. Kontaktlarni ko‘rish\n"
            "3. Kontaktni o'chirish\n"
            "4. Kontaktni tahrirlash\n"
            "5. SMS yuborish\n"
            "6. SMSlarni ko‘rish\n"
            "7. SMS o'chirish\n"
            "8. Chiqish\n>>> "
        )

        if tanlov == "1":
            phone.add_contact()
        elif tanlov == "2":
            phone.view_contacts()
        elif tanlov == "3":
            phone.delete_contact()
        elif tanlov == "4":
            phone.edit_contact()
        elif tanlov == "5":
            phone.send_sms()
        elif tanlov == "6":
            phone.view_sms()
        elif tanlov == "7":
            phone.delete_sms()
        elif tanlov == "8":
            print("\n Dastur tugadi.")
            break
        else:
            print(" Noto‘g‘ri tanlov!\n")


my_phone = Phone("User1")
phone_manager(my_phone)

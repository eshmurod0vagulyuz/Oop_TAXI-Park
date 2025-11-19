from random import choice


class Product:
    def __init__(self, title, price, year, type_):
        self.title = title
        self.price = price
        self.year = year
        self.type = type_


class Shop:
    def __init__(self, title, phone):
        self.title = title
        self.phone = phone
        self.baza = []

    def add_product(self, type_name):
        title = input("title: ")
        price = input("price: ")
        year = input("year: ")
        p1 = Product(title, price, year, type_name)
        self.baza.append(p1)
        print("Mahsulot qo'shildi!\n")

    def add_all(self):
        while True:
            tanlov = input("1.Add Water\n2.Add Food\n3.Add Fruits\n4.Break\n ")
            if tanlov == "1":
                self.add_product("water")
            elif tanlov == "2":
                self.add_product("food")
            elif tanlov == "3":
                self.add_product("fruits")
            elif tanlov == "5":
                break
            else:
                print("Noto'g'ri raqam kiritildi\n")

    def view_all(self):
        while True:
            tanlov = input("1. View water\n2. View food\n3. View fruits\n4. View all\n5.Break\n>>> ")

            if tanlov == "1":
                self.view_type("water")
            elif tanlov == "2":
                self.view_type("food")
            elif tanlov == "3":
                self.view_type("fruits")
            elif tanlov == "4":
                self.view_type()
            elif tanlov == "5":
                break
            else:
                print("Noto'g'ri raqam kiritildi\n")

    def view_type(self, type_name=None):
        if not self.baza:
            print("Mahsulotlar mavjud emas!\n")
            return

        for i, item in enumerate(self.baza, 1):
            if type_name is None or item.type == type_name:
                print(f"{i}. {item.title} | {item.price} | {item.year} | {item.type}")

    def delete_product(self):
        self.view_type()
        index = input("\n O'chirmoqchi bo'lgan mahsulot raqamini kiriting: ")

        if index == "0":
            return

        try:
            index = int(index) - 1
            deleted = self.baza.pop(index)
            print(f"Mahsulot o'chirildi: {deleted.title}\n")
        except:
            print("Xato raqam kiritildi\n")

    def edit_product(self):
        self.view_type()
        index = input("\n Tahrirlamoqchi bo'lgan mahsulot raqamini kiriting : ")

        if index == "0":
            return

        try:
            index = int(index) - 1
            product = self.baza[index]

            print(f"\n Hozirgi qiymatlar:")
            print(f"title: {product.title}, price: {product.price}, year: {product.year}, type: {product.type}")

            new_title = input("Yangi title: ")
            new_price = input("Yangi price: ")
            new_year = input("Yangi year: ")

            if new_title: product.title = new_title
            if new_price: product.price = new_price
            if new_year: product.year = new_year

            print("\nMahsulot yangilandi!\n")

        except:
            print("Xato raqam kiritildi \n")


def shop_manager(shop: Shop):
    while True:
        kod = input("1. Add Products\n2. View Products\n3. Edit Product\n4. Delete Product\n5. break ")

        if kod == "1":
            shop.add_all()
        elif kod == "2":
            shop.view_all()
        elif kod == "3":
            shop.edit_product()
        elif kod == "4":
            shop.delete_product()
        elif kod == "5":
            break
        else:
            print("Noto'g'ri raqam kiritildi")


shop1 = Shop('Shop1', '+998911234567')
shop_manager(shop1)

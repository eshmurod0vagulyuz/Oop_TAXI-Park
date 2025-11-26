class Car:
    def __init__(self, model, number):
        self.model = model
        self.number = number
        self.status = False
        self.driver = None

    def __str__(self):
        status = "Ijarada" if self.status else "Bo'sh"
        driver = self.driver.name if self.driver else "Haydovchi yo'q"
        return f"{self.model} | {self.number} | {status} | {driver}"


class Driver:
    def __init__(self, name, phone):
        self.name = name
        self.phone = phone
        self.is_busy = False
        self.car = None

    def __str__(self):
        status = "Band" if self.is_busy else "Bo'sh"
        car = self.car.model if self.car else "Mashina yo'q"
        return f"{self.name} | {self.phone} | {status} | {car}"


class CarSystem:
    def __init__(self):
        self.cars = []
        self.drivers = []


    def add_car(self):
        model = input("Mashina modelini kiriting: ")
        number = input("Mashina raqamini kiriting: ")
        self.cars.append(Car(model, number))
        print("Mashina  qo'shildi!")

    def delete_car(self):
        number = input("O'chiriladigan mashina raqamini kiriting: ")
        for car in self.cars:
            if car.number == number:
                if car.status:
                    print("Bu mashina ijarada!")
                    return
                self.cars.remove(car)
                print("Mashina o'chirildi!")
                return
        print("Mashina topilmadi!")

    def rent_car(self):
        number = input("Ijaraga beriladigan mashina raqami: ")
        for car in self.cars:
            if car.number == number:
                if car.status:
                    print("Bu mashina allaqachon ijarada!")
                    return

                free_drivers = [d for d in self.drivers if not d.is_busy]

                if not free_drivers:
                    print("Bo'sh haydovchi yo'q.")
                    return

                print("\n--- Bo'sh haydovchilar ---")
                for i, d in enumerate(free_drivers, start=1):
                    print(f"{i}. {d.name} ({d.phone})")

                index = int(input("Haydovchi tanlang: ")) - 1

                if index not in range(len(free_drivers)):
                    print("Xato tanlov!")
                    return

                driver = free_drivers[index]

                car.status = True
                car.driver = driver
                driver.is_busy = True
                driver.car = car

                print(f"{car.model} mashinasi {driver.name} haydovchiga berildi!")
                return

        print("Mashina topilmadi!")

    def return_car(self):
        number = input("Qaytarilayotgan mashina raqami: ")
        for car in self.cars:
            if car.number == number:
                if not car.is_rented:
                    print("Bu mashina ijarada emas!")
                    return

                driver = car.driver
                car.status = False
                car.driver = None

                if driver:
                    driver.is_busy = False
                    driver.car = None

                print("Mashina qaytarildi!")
                return

        print("Mashina topilmadi!")

    def view_cars(self):
        print("\n--- Barcha mashinalar ---")
        if not self.cars:
            print("Mashinalar yo'q.")
        else:
            for car in self.cars:
                print(car)

    def view_busy_cars(self):
        busy = [car for car in self.cars if car.status]
        print("\n--- Band mashinalar ---")
        if not busy:
            print("Band mashina yo'q.")
        else:
            for car in busy:
                print(car)

    def view_free_cars(self):
        free = [car for car in self.cars if not car.status]
        print("\n--- Bo'sh mashinalar ---")
        if not free:
            print("Bo'sh mashina yo'q.")
        else:
            for car in free:
                print(car)


    def add_driver(self):
        name = input("Haydovchi ismini kiriting: ")
        phone = input("Haydovchi TEL raqami: ")
        self.drivers.append(Driver(name, phone))
        print("Haydovchi qo'shildi!")

    def delete_driver(self):
        phone = input("O'chirish uchun haydovchi raqami: ")
        for driver in self.drivers:
            if driver.phone == phone:
                if driver.is_busy:
                    print("Bu haydovchi band!")
                    return
                self.drivers.remove(driver)
                print("Haydovchi o'chirildi!")
                return
        print("Haydovchi topilmadi!")

    def view_drivers(self):
        print("\n--- Barcha haydovchilar ---")
        if not self.drivers:
            print("Haydovchilar yo'q.")
        else:
            for driver in self.drivers:
                print(driver)

    def view_busy_drivers(self):
        busy = [d for d in self.drivers if d.is_busy]
        print("\n--- Band haydovchilar ---")
        if not busy:
            print("Band haydovchi yo'q.")
        else:
            for d in busy:
                print(d)

    def view_free_drivers(self):
        free = [d for d in self.drivers if not d.is_busy]
        print("\n--- Bo'sh haydovchilar ---")
        if not free:
            print("Bo'sh haydovchi yo'q.")
        else:
            for d in free:
                print(d)



system = CarSystem()

while True:
    print("""
============ MENU ============
1. Mashinalar
2. Haydovchilar
3. Chiqish
""")
    choice = input("Tanlang: ")

    if choice == "1":
        print("""
--- Mashinalar menyusi ---
1. Mashina qo'shish
2. Mashina o'chirish
3. Mashinani ijaraga berish
4. Mashinani qaytarish
5. Barcha mashinalar
6. Band mashinalar
7. Bo'sh mashinalar
""")
        c = input("Tanlang: ")
        if c == "1": system.add_car()
        elif c == "2": system.delete_car()
        elif c == "3": system.rent_car()
        elif c == "4": system.return_car()
        elif c == "5": system.view_cars()
        elif c == "6": system.view_busy_cars()
        elif c == "7": system.view_free_cars()
        else: print("Xato buyruq!")

    elif choice == "2":
        print("""
--- Haydovchilar menyusi ---
1. Haydovchi qo'shish
2. Haydovchini o'chirish
3. Barcha haydovchilar
4. Band haydovchilar
5. Bo'sh haydovchilar
""")
        d = input("Tanlang: ")
        if d == "1": system.add_driver()
        elif d == "2": system.delete_driver()
        elif d == "3": system.view_drivers()
        elif d == "4": system.view_busy_drivers()
        elif d == "5": system.view_free_drivers()
        else: print("Xato buyruq!")

    elif choice == "3":
        print("Dastur tugadi!")
        break

    else:
        print("Noto'g'ri tanlov!")

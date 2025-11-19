class Product:
    def __init__(self, title, price,production_year,expiration_year,country,type):
        self.title = title
        self.price = price
        self.production_year = production_year
        self.expiration_year = expiration_year
        self.country = country
        self.type = type

product=Product('milka','30000','2025','2026','USA','chocolate')
baza=[product]

def view_product(s:list):
    count=0
    for item in s:
        count+=1
        print(f'{count}. title:{item.title} price:{item.price} production_year{item.production_year} expiration_year{item.expiration_year} country:{item.country} type:{item.type}')
# view_product(baza)

def add_product(s:list):
    title =input("title:")
    price = input("price:")
    production_year = input("production year:")
    expiration_year = input("expiration year:")
    country = input("country:")
    type = input("type:")

    a=Product(title,price,production_year,expiration_year,country,type)
    s.append(a)
# add_product(baza)


def Product_manager(s:list):
    while True:
        code=input(" 1.view_product\n 2.add_product\n 3.break")
        if code=='1':
            view_product(s)
        elif code=='2':
            add_product(s)
        elif code=='3':
            break

Product_manager(baza)
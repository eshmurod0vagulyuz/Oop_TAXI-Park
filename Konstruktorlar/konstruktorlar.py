# class Person:
#     def __init__(self, name, phone):
#         self.name = name
#         self.phone = phone
#         print("Person created")
#     def show(self):
#         print("Hello my name is " + self.name)
#
#     def details(self):
#         print(self.name)
#         print(self.phone)
#
# s1=Person("Sam",1)
# s1.show()
#
# del s1


# class Student(object):
#     def __init__(self, name, phone, email):
#         self.name = name
#         self.phone = phone
#
#     def __str__(self):
#         return 'student objekkt'
#
#     def info(self):
#         print(f'name:{self.name}  phone:{self.phone}')
#
# s1=Student('ali', '+9112345678')
# s2=Student('ali2', '+9112366678')
# s3=Student('ali3', '+9112366678')
# data=[s1,s2,s3]
# def view():
#     for item in data:
#         print(item)
# s1.info()



# class Car:
#     total = 0
#     def __init__(self, brand, model, year):
#         self.brand = brand
#         self.model = model
#         self.year = year
#
#     @classmethod
#     def get_total(cls):
#         return cls.total
#     def get_total(self):
#         return self.total

# class MathUtils:
#     @staticmethod
#     def add(a, b):
#         return a + b
#     @staticmethod
#     def summ(a, b):
#         return sum(a, b)
#
# test_obj=MathUtils()


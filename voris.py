#Inheritance-->Vorislik

class Kompyuter:
    def __init__(self,name,age):
        self.name=name
        self.age=age

    def a(self):
        return f'{self.age} yillik komyuter {self.name} nomi'

kompyuter=Kompyuter("Lenovo",2019)
print(kompyuter.a())

class Noutbook(Kompyuter):
    def __init__(self, name, age,rangi):
        super().__init__(name, age)
        self.rangi=rangi
    
    def a(self):
        return f'{self.name} nomli noutbookning rangi {self.rangi} yili esa {self.age}'
noutbook=Noutbook("hp",2023,"qora")
print(noutbook.a())

class Planshet(Kompyuter):
    def __init__(self, name, age, xotira):
        super().__init__(name, age)
        self.xotira=xotira
    
    def a(self):
        return f"{super().a()}  planshet bu {self.xotira} xotirasi 1TRB"

planshet=Planshet("IP at ",2024,1)
print(planshet.a())
print("_"*40)

#2
class Xodim:
    def __init__(self,name,age):
        self.name=name
        self.age=age

    def a(self):
        return f'{self.age} xodimning yili ismi {self.name} sohasi Dasturchi'

xodim=Xodim("Meneger","18 yoshdan kattalar bo'lsin")
print(xodim.a())

class Meneger(Xodim):
    def __init__(self, name, age,tajriba,meneger):
        super().__init__(name, age)
        self.tajriba=tajriba
        self.meneger=meneger
    
    def a(self):
        return f'{self.name} Ismi {self.meneger} bu soha uning tajribasi esa {self.tajriba}-yillik xodimning  yili esa {self.age}'
meneger=Meneger("Odil",2023,11,"Menger")
print(meneger.a())

class Dasturchi(Xodim):
    def __init__(self, name, age, ureveng):
        super().__init__(name, age)
        self.ureveng=ureveng
    
    def a(self):
        return f"{super().a()}   bu xodimning {self.ureveng}yillik tajribasi bor"

dasturchi=Dasturchi("Muhammadamin ",2024,3)
print(dasturchi.a())
print("_" * 40)

# 4
class Transport:
    def __init__(self,name,age):
        self.name=name
        self.age=age

    def a(self):
        return f'{self.age} nechinchi yili ishlab chiqarilgani {self.name} nomi'

transport=Transport("Avtobus yoki Samolyot",1998)
print(transport.a())

class Avtobus(Transport):
    def __init__(self, name, age,rangi):
        super().__init__(name, age)
        self.rangi=rangi
    
    def a(self):
        return f'{self.name} nomi {self.rangi} rangi {self.age} yili'
avtobus=Avtobus("MAN Avtobusi",2023,"ko'k")
print(avtobus.a())

class Samolyot(Transport):
    def __init__(self, name, age, kattaligi):
        super().__init__(name, age)
        self.kattaligi=kattaligi
    
    def a(self):
        return f"{super().a()}  bu samolyotning uzunligi {self.kattaligi}"

samolyot=Samolyot("Bo'yin samalyoti",2024,"560 metr ga 980 metr")
print(samolyot.a())
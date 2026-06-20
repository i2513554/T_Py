class Vehiculo:
    def __init__(self,marca, modelo, year):
        self.marca = marca
        self.modelo = modelo
        self.year = year
    def informacion_vehicular(self):
        return f"marca:{self.marca}\nmodelo:{self.modelo}\nyear:{self.year}"
    def encender(self):
        print ("encendiendo el vehiculo...")
        return "vehiculo encendido"
    def desplazarse(self):   
        pass     
    def apagar(self):
        print ("apagando el vehiculo...")
        return "vehiculo apagado"

class Auto(Vehiculo):
    def desplazarse(self):
        return "Auto en movimiento..."
class Moto(Vehiculo):
    def desplazarse(self):
        return "vehiculo motorizado en movimiento..."
         
Auto_1 = Auto ("Hyundai","Kona","2025")
Moto_1 = Moto("Yamaha", "NEO","2026")

print(Moto_1.informacion_vehicular())
print("-"*25)
print(Moto_1.encender())
print(Moto_1.desplazarse())
print(Moto_1.apagar())
print("-"*25)
print(Auto_1.informacion_vehicular())
print("-"*25)
print(Auto_1.encender())
print(Auto_1.desplazarse())
print(Auto_1.apagar())

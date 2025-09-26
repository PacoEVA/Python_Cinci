a = ""
b = 1 
c = 1.0
d = False
e = []
f = {
    'id':1
}
i = 10

if(1 > 2):
    print('hola')
    
while(1 < i):
    print('Estoy en python a')
    
for valores in e:
    print(valores)



# POO

class Judador():
    Nombre = ""
    Edad = 0
    Equipo = ""
    Dorsal = 0
    
    def __init__(self, nombre, edad, equipo, dorsal):
        self.Nombre = nombre
        self.Edad = edad
        self.Equipo = equipo,
        self.Dorsal = dorsal 
        
    
Fulano = Judador("Fulano", 20, "FCB", 10)

class Animal():
    especie = ""
    
    def __init__(self, especie):
        self.especie = especie
    
    def Ladrar():
        print('Holaaaa')
    
class Perro(Animal):
    nombre = ""
    color = ""
    
    def __init__(self, especie, nombre, color):
        super().__init__(especie)
        self.nombre = nombre
        color = color

Bruno = Perro("Chauchau", "Bruno", "Blanco")
Bruno.Ladrar()
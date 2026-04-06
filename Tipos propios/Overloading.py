class Fraccion:
    def __init__(self, n, d):
        self.num = n
        self.den = d 
    
    def __str__(self):
        return f"{self.num}/{self.den}"
    
    def __mul__(self, fraccion): #para la multiplicación de dos tipos propios (o clases)
        n = self.num * fraccion.num
        d = self.den * fraccion.den
        return Fraccion(n,d)
    
    def __add__(self): #para la suma de dos tipos propios
        pass
    
    def __sub__(self): #para la resta de dos tipos propios
        pass
    
    def __lt__(self): #para la operacion < entre dos tipos propios
        pass

    def __ge__(self): #para la operacion >= entre dos tipos propios
        pass
    
print(Fraccion(3,2)*Fraccion(4,3))

import random 
class Dado:
    def __init__(self):
        self.num = None
        
    def lanzar(self):
        self.num = random.randint(1,6)
        
    def __le__(self, dado): #para la operacion <= de dos tipos propios (o clases)
        return self.num <= dado.num
    
dado1 = Dado()
dado2 = Dado()
dado1.lanzar()
dado2.lanzar()
print(f"El dado 1 es: {dado1.num} y el dado 2 es: {dado2.num}")
if dado1 <= dado2:
    print("El dado 2 es mayor o igual que el dado 1!")
else:
    print("El dado 1 es mayor!")
    

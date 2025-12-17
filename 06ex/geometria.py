class Figura:
    def __init__(self, id):
        self.id = id

    def Cperimetro(self):
        print("No tiene!")
    
    def Carea(self):
        print("No tiene!")
    
class Rectangulo(Figura):
    def __init__(self, id, altura, base):
        super().__init__(id)
        self.altura = altura
        self.base = base
    
    def Cperimetro(self):
        self.perimetro = 2*(self.altura+self.base)
        return self.perimetro
    
    def Carea(self):
        self.area = self.altura*self.base
        return self.area

class Circulo(Figura):
    def __init__(self, id, radio):
        super().__init__(id)
        self.radio = radio

    def Cperimetro(self):
        self.perimetro = self.radio*6.28318
        return self.perimetro
    
    def Carea(self):
        self.area = 3.14159*self.radio**2
        return self.area

class Triangulo(Figura):
    def __init__(self, id, lado1, lado2, lado3):
        super().__init__(id)
        self.lado1 = lado1
        self.lado2 = lado2
        self.lado3 = lado3
    
    def Cperimetro(self):
        self.perimetro = self.lado1+self.lado2+self.lado3
        return self.perimetro
    
    def Carea(self):
        self.sp = self.perimetro/2
        self.area = (self.sp*(self.sp-self.lado1)*(self.sp-self.lado2)*(self.sp-self.lado3))**(1/2)
        return self.area

if __name__ == "__main__":
    lista = []
    lista.append(Triangulo("T01", 2, 2, 2))
    lista.append(Circulo("C01", 4))
    lista.append(Rectangulo("R01", 4, 8))

    for i in lista:
        print(f"Perimetro de la figura {i.id}: {i.Cperimetro()}")
        print(f"Area de la figura {i.id}: {i.Carea()}")
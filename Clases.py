class Marcador:
    def __init__(self, color='azul', tamaño='mediano', marca='Avalanche'):
        self.color = color
        self.tamaño = tamaño
        self.marca = marca
    def marck(self):
        print(f"Marca: {self.marca}")
    def pinta(self):
        print(f"Color: {self.color}")
    def tamano(self):
        print(f"Tamaño: {self.tamaño}")
    def saludo(self):
        print('Hola, estoy aprendiendo clases en Python')
        self.marck()

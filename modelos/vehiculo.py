class Vehiculo:
    """
    Clase base que representa un vehículo.
    Aplica encapsulación y será heredada.
    """

    def __init__(self, marca):
        self.marca = marca
        self.__velocidad = 0  # atributo encapsulado

    def acelerar(self, cantidad):
        self.__velocidad += cantidad

    def get_velocidad(self):
        return self.__velocidad

    def mover(self):
        return "El vehículo se está moviendo"
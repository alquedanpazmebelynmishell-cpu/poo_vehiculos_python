from modelos.vehiculo import Vehiculo

class Moto(Vehiculo):
    """
    Clase derivada que hereda de Vehiculo.
    Aplica polimorfismo.
    """
    def mover(self):
        return "La moto avanza entre los autos"
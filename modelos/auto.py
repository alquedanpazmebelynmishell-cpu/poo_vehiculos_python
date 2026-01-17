from modelos.vehiculo import Vehiculo

class Auto(Vehiculo):
    """
    Clase derivada que hereda de Vehiculo.
    Aplica polimorfismo.
    """
    def mover(self):
        return "El auto avanza por la carretera"
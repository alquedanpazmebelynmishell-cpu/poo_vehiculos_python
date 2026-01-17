from modelos.auto import Auto
from modelos.moto import Moto

def ejecutar_demo():
    """
    Función que crea instancias y demuestra el polimorfismo.
    """
    auto = Auto("Toyota")
    moto = Moto("Yamaha")

    auto.acelerar(60)
    moto.acelerar(80)

    print(auto.mover())
    print(f"Velocidad del auto: {auto.get_velocidad()}")

    print(moto.mover())
    print(f"Velocidad de la moto: {moto.get_velocidad()}")
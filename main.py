from modelo import Gimnasio
from vista import VistaGimnasio, VistaCompacta
from controlador import ControladorGimnasio

modelo = Gimnasio()
vista = VistaGimnasio()
controlador = ControladorGimnasio(modelo, vista)
controlador.iniciar()
class ControladorGimnasio:
    def __init__(self, modelo, vista):
        self.modelo = modelo
        self.vista = vista

    def iniciar(self):
        while True:
            opcion = self.vista.mostrar_menu()

            try:
                if opcion == "1":
                    nombre, precio, cupos = self.vista.pedir_datos_clase()
                    clase = self.modelo.registrar(nombre, precio, cupos)
                    self.vista.mostrar_mensaje(
                        f"Clase '{clase.nombre}' registrada con código {clase.codigo}."
                    )

                elif opcion == "2":
                    self.vista.mostrar_clases(self.modelo.clases)

                elif opcion == "3":
                    codigo, cantidad = self.vista.pedir_inscripcion()
                    inscripcion, clase = self.modelo.inscribir(codigo, cantidad)
                    self.vista.mostrar_mensaje(
                        f"Inscripción N.º {inscripcion.numero} registrada. Total: ${inscripcion.total:.2f}. Quedan {clase.cupos} cupos."
                    )

                elif opcion == "4":
                    nombre = self.vista.pedir_nombre()
                    resultados = self.modelo.buscar(nombre)
                    self.vista.mostrar_clases(resultados)

                elif opcion == "5":
                    numero = self.vista.pedir_numero_inscripcion()
                    inscripcion, clase = self.modelo.anular(numero)
                    self.vista.mostrar_mensaje(
                        f"Se anula y vuelven {inscripcion.cantidad} cupos al código {clase.codigo}."
                    )

                elif opcion == "6":
                    self.vista.mostrar_inscripciones(self.modelo.inscripciones)

                elif opcion == "7":
                    total_clases, cupos_libres, activas, anuladas, total_recaudado, clases_llenas = self.modelo.reporte()
                    self.vista.mostrar_reporte(
                        total_clases, cupos_libres, activas, anuladas, total_recaudado, clases_llenas
                    )

                elif opcion == "8":
                    self.modelo.guardar()
                    self.vista.mostrar_mensaje("Archivos guardados. Saliendo del sistema...")
                    break

                else:
                    self.vista.mostrar_error("opción no válida.")

            except ValueError as error:
                self.vista.mostrar_error(error)
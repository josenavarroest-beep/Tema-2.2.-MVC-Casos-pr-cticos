class VistaGimnasio:
    def mostrar_menu(self):
        print("\n=== GIMNASIO TEC FIT ===")
        print("1. Registrar clase grupal")
        print("2. Mostrar clases grupales")
        print("3. Inscribir")
        print("4. Buscar por nombre")
        print("5. Anular inscripción")
        print("6. Mostrar inscripciones")
        print("7. Reporte general")
        print("8. Salir (guarda los archivos)")
        return input("Seleccione una opción: ")

    def pedir_datos_clase(self):
        nombre = input("Nombre de la clase: ")
        precio = float(input("Precio: "))
        cupos = int(input("Cupos: "))
        return nombre, precio, cupos

    def pedir_inscripcion(self):
        codigo = int(input("Código de la clase: "))
        cantidad = int(input("Cantidad de cupos (máx. 3): "))
        return codigo, cantidad

    def pedir_nombre(self):
        return input("Nombre a buscar: ")

    def pedir_numero_inscripcion(self):
        return int(input("Número de inscripción a anular: "))

    def mostrar_clases(self, clases):
        if len(clases) == 0:
            print("No hay clases registradas.")
            return
        print("\nCÓDIGO | NOMBRE          | PRECIO | CUPOS")
        print("-" * 45)
        for c in clases:
            print(f"{c.codigo:<6} | {c.nombre:<15} | ${c.precio:<5.2f} | {c.cupos}")

    def mostrar_inscripciones(self, inscripciones):
        if len(inscripciones) == 0:
            print("No hay inscripciones registradas.")
            return
        print("\nN.º | CLASE | CANT. | TOTAL  | FECHA            | ESTADO")
        print("-" * 62)
        for i in inscripciones:
            print(f"{i.numero:<3} | {i.codigo_clase:<5} | {i.cantidad:<5} | ${i.total:<5.2f} | {i.fecha:<16} | {i.estado}")

    def mostrar_reporte(self, total_clases, cupos_libres, activas, anuladas, total_recaudado, clases_llenas):
        print("\n=== REPORTE GENERAL ===")
        print(f"Clases registradas     : {total_clases}")
        print(f"Cupos libres           : {cupos_libres}")
        print(f"Inscripciones activas  : {activas}")
        print(f"Inscripciones anuladas : {anuladas}")
        print(f"Total recaudado        : ${total_recaudado:.2f}")
        if len(clases_llenas) == 0:
            print("Clases llenas          : Ninguna")
        else:
            print("Clases llenas          :", ", ".join(clases_llenas))

    def mostrar_mensaje(self, mensaje):
        print(mensaje)

    def mostrar_error(self, error):
        print(f"Error: {error}")


# Reto (Parte 5): hereda todo de VistaGimnasio y solo sobrescribe cómo muestra
class VistaCompacta(VistaGimnasio):
    def mostrar_menu(self):
        print("\n[TEC FIT] 1:Registrar | 2:Clases | 3:Inscribir | 4:Buscar | 5:Anular | 6:Inscripciones | 7:Reporte | 8:Salir")
        return input("Opción: ")

    def mostrar_clases(self, clases):
        for c in clases:
            alerta = "!" if c.cupos < 5 else " "
            print(alerta, c)

    def mostrar_inscripciones(self, inscripciones):
        for i in inscripciones:
            print(i)
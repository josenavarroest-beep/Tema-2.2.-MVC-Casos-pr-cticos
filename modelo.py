from datetime import datetime


class ClaseGrupal:
    def __init__(self, codigo, nombre, precio, cupos):
        self.codigo = codigo
        self.nombre = nombre
        self.precio = precio
        self.cupos = cupos

    def __str__(self):
        return f"Código: {self.codigo} | Nombre: {self.nombre} | Precio: ${self.precio:.2f} | Cupos: {self.cupos}"


class Inscripcion:
    def __init__(self, numero, codigo_clase, cantidad, total, fecha, estado="Activa"):
        self.numero = numero
        self.codigo_clase = codigo_clase
        self.cantidad = cantidad
        self.total = total
        self.fecha = fecha
        self.estado = estado

    def __str__(self):
        return f"N.º {self.numero} | Clase: {self.codigo_clase} | Cantidad: {self.cantidad} | Total: ${self.total:.2f} | Fecha: {self.fecha} | Estado: {self.estado}"


class Gimnasio:
    def __init__(self):
        self.clases = []
        self.inscripciones = []
        self.cargar()

    def cargar(self):
        self.clases = []
        self.inscripciones = []

        # Cargar clases.txt (si no existe, crea las 3 iniciales)
        try:
            archivo = open("clases.txt", "r", encoding="utf-8")
            for linea in archivo:
                if linea.strip() != "":
                    datos = linea.strip().split(",")
                    clase = ClaseGrupal(int(datos[0]), datos[1], float(datos[2]), int(datos[3]))
                    self.clases.append(clase)
            archivo.close()
        except FileNotFoundError:
            self.clases = [
                ClaseGrupal(1, "Bailoterapia", 3.00, 25),
                ClaseGrupal(2, "Spinning", 4.00, 15),
                ClaseGrupal(3, "Yoga", 3.50, 12)
            ]
            self.guardar()

        # Cargar inscripciones.txt (si existe)
        try:
            archivo = open("inscripciones.txt", "r", encoding="utf-8")
            for linea in archivo:
                if linea.strip() != "":
                    datos = linea.strip().split(",")
                    inscripcion = Inscripcion(
                        int(datos[0]),
                        int(datos[1]),
                        int(datos[2]),
                        float(datos[3]),
                        datos[4],
                        datos[5]
                    )
                    self.inscripciones.append(inscripcion)
            archivo.close()
        except FileNotFoundError:
            pass

    def guardar(self):
        archivo_clases = open("clases.txt", "w", encoding="utf-8")
        for c in self.clases:
            archivo_clases.write(f"{c.codigo},{c.nombre},{c.precio:.2f},{c.cupos}\n")
        archivo_clases.close()

        archivo_ins = open("inscripciones.txt", "w", encoding="utf-8")
        for i in self.inscripciones:
            archivo_ins.write(f"{i.numero},{i.codigo_clase},{i.cantidad},{i.total:.2f},{i.fecha},{i.estado}\n")
        archivo_ins.close()

    def registrar(self, nombre, precio, cupos):
        nombre = nombre.strip()
        if nombre == "":
            raise ValueError("el nombre es obligatorio.")
        if "," in nombre:
            raise ValueError("el nombre no puede contener comas.")
        if precio <= 0:
            raise ValueError("el precio debe ser mayor que 0.")
        if cupos <= 0:
            raise ValueError("los cupos deben ser mayores que 0.")

        mayor = 0
        for c in self.clases:
            if c.codigo > mayor:
                mayor = c.codigo
        nuevo_codigo = mayor + 1

        nueva_clase = ClaseGrupal(nuevo_codigo, nombre, precio, cupos)
        self.clases.append(nueva_clase)
        return nueva_clase

    def buscar_por_codigo(self, codigo):
        for clase in self.clases:
            if clase.codigo == codigo:
                return clase
        return None

    def buscar(self, nombre):
        encontradas = []
        for clase in self.clases:
            if nombre.strip().lower() in clase.nombre.lower():
                encontradas.append(clase)
        return encontradas

    def inscribir(self, codigo_clase, cantidad):
        clase = self.buscar_por_codigo(codigo_clase)
        if clase is None:
            raise ValueError("no existe ese código.")
        if cantidad <= 0:
            raise ValueError("la cantidad debe ser mayor que 0.")
        if cantidad > 3:
            raise ValueError("máximo 3 cupos por inscripción.")
        if cantidad > clase.cupos:
            raise ValueError(f"solo hay {clase.cupos} cupos disponibles.")

        clase.cupos = clase.cupos - cantidad

        mayor = 0
        for i in self.inscripciones:
            if i.numero > mayor:
                mayor = i.numero
        numero = mayor + 1

        total = clase.precio * cantidad
        fecha = datetime.now().strftime("%Y-%m-%d %H:%M")

        nueva_inscripcion = Inscripcion(numero, codigo_clase, cantidad, total, fecha, "Activa")
        self.inscripciones.append(nueva_inscripcion)
        return nueva_inscripcion, clase

    def anular(self, numero):
        inscripcion_encontrada = None
        for ins in self.inscripciones:
            if ins.numero == numero:
                inscripcion_encontrada = ins

        if inscripcion_encontrada is None:
            raise ValueError("no existe ese número de inscripción.")
        if inscripcion_encontrada.estado == "Anulada":
            raise ValueError("ya está anulada.")

        inscripcion_encontrada.estado = "Anulada"
        clase = self.buscar_por_codigo(inscripcion_encontrada.codigo_clase)
        if clase is not None:
            clase.cupos = clase.cupos + inscripcion_encontrada.cantidad

        return inscripcion_encontrada, clase

    def reporte(self):
        total_clases = len(self.clases)
        cupos_libres = 0
        clases_llenas = []

        for c in self.clases:
            cupos_libres = cupos_libres + c.cupos
            if c.cupos == 0:
                clases_llenas.append(c.nombre)

        activas = 0
        anuladas = 0
        total_recaudado = 0.0

        for i in self.inscripciones:
            if i.estado == "Activa":
                activas = activas + 1
                total_recaudado = total_recaudado + i.total
            else:
                anuladas = anuladas + 1

        return total_clases, cupos_libres, activas, anuladas, total_recaudado, clases_llenas
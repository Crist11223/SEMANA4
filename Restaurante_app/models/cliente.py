class Cliente:
    def __init__(self, nombre, correo, telefono):
        self.nombre = nombre
        self.correo = correo
        self.telefono = telefono

    def mostrar_informacion(self):
        print(f"Nombre: {self.nombre}")
        print(f"Correo: {self.correo}")
        print(f"Teléfono: {self.telefono}")

    def __str__(self):
        return f"Cliente:{self.nombre}, correo={self.correo}, telefono={self.telefono}"
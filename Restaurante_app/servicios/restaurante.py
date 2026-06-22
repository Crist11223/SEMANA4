class Restaurante:
    def __init__(self, nombre):
        self.nombre = nombre
        self.menu = []
        self.clientes = []

    def agregar_producto(self, producto):
        self.menu.append(producto)

    def agregar_cliente(self, cliente):
        self.clientes.append(cliente)

    def mostrar_menu(self):
        print(f"Menú del restaurante {self.nombre}:")
        for producto in self.menu:
            print(producto)

    def mostrar_clientes(self):
        print(f"Clientes del restaurante {self.nombre}:")
        for cliente in self.clientes:
            print(cliente)
from models.cliente import Cliente
from models.producto import Producto    
from servicios.restaurante import Restaurante

restaurante1 = Restaurante("La comida sabrosita")
restaurante2 = Restaurante("Comida deliciosas")

producto1 = Producto(1, "Pizza", 3.50)
producto2 = Producto(2, "Hamburguesa", 2.50)

cliente1 = Cliente("Juan Perez", "juan@email.com", "098765432")
cliente2 = Cliente("Maria Gomez", "maria@email.com", "098453721")

restaurante1.agregar_cliente(cliente1)
restaurante1.agregar_producto(producto1)

restaurante2.agregar_cliente(cliente2)
restaurante2.agregar_producto(producto2)

restaurante1.mostrar_clientes()
restaurante1.mostrar_menu()

restaurante2.mostrar_clientes()
restaurante2.mostrar_menu()
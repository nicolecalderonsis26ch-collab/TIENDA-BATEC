from producto import Producto   
class Producto_Fisico(Producto):     
    def __init__(self, nombre, precio, cantidad, peso_kg):         
        super().__init__(nombre, precio, cantidad)         
        self.peso_kg = peso_kg       
        def calcular_envio(self):         
            return self.peso_kg * 8   # Bs 8 por kg     
class Producto_Digital(Producto):     
    def calcular_envio(self):         return 0   
            # los productos digitales no tienen costo de envío 
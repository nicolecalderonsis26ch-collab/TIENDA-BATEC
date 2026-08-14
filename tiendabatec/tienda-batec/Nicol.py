from abc import ABC, abstractmethod   

class Producto(ABC):    
    def __init__(self, nombre, precio, cantidad):         
        self.nombre = nombre         
        self.__precio = precio               
        self.cantidad = cantidad      
    @property     
    def precio(self):         
        return self.__precio      
    @precio.setter     
    def precio(self, nuevo_precio):         
        if nuevo_precio < 0:             
            raise ValueError("El precio no puede ser negativo")         
        self.__precio = nuevo_precio       
    def calcular_subtotal(self):         
        return self.precio * self.cantidad       
    @abstractmethod     
    def calcular_envio(self):         
            pass       
    def __str__(self):   
        return f"{self.nombre} - {self.cantidad} unidades - Bs {self.precio}" 
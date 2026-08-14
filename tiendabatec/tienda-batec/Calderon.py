from productos_especifics import Producto_Fisico, Producto_Digital   
productos = [     
        Producto_Fisico("Mouse inalámbrico", 45.0, 3, peso_kg=0.3),     
        Producto_Fisico("Teclado mecánico", 120.0, 2, peso_kg=0.9),    
        Producto_Digital("Licencia antivirus", 60.0, 1), 
        ]   
for p in productos:     
    print(p)     
    print("  Subtotal:", p.calcular_subtotal())     
    print("  Envío:", p.calcular_envio())   # polimorfismo: cada uno responde distinto s
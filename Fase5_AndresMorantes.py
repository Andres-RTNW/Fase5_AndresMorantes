# Universidad Nacional Abierta y a Distancia - UNAD
# Curso: Fundamentos de Programación
# Fase 5 - Evaluación Final POA
# Problema 3: Auditoría de inventario y reabastecimiento
# Estudiante: Andres Enrique Morantes Benítez
# Grupo: 213022_730

class Articulo:
    def __init__(self, codigo, nombre, stock_actual, stock_minimo):
        self.codigo = codigo
        self.nombre = nombre
        self.stock_actual = stock_actual
        self.stock_minimo = stock_minimo

    def calcular_cantidad_pedir(self):
        return max(0, self.stock_minimo - self.stock_actual)

    def mostrar_informacion(self):
        print(f"Código: {self.codigo}")
        print(f"Artículo: {self.nombre}")
        print(f"Stock actual: {self.stock_actual}")
        print(f"Stock mínimo requerido: {self.stock_minimo}")
        print(f"Cantidad a pedir: {self.calcular_cantidad_pedir()}")
        print("-" * 38)


inventario = [
    Articulo("A001", "Teclado", 8, 15),
    Articulo("A002", "Mouse", 20, 10),
    Articulo("A003", "Monitor", 4, 8),
    Articulo("A004", "Cable HDMI", 30, 25),
    Articulo("A005", "Disco SSD", 3, 10)
]

print("LISTA DE PEDIDOS PARA REABASTECIMIENTO")
print("-" * 38)

for articulo in inventario:
    articulo.mostrar_informacion()

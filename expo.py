from math import pi

# 1. Abstracción: La clase base (Padre)
class FiguraGeometrica:
    """
    Clase abstracta que sirve como plantilla para todas las figuras.
    Define la interfaz común que todas las figuras deben tener.
    """
    def __init__(self):
        # Este constructor no hace nada, pero las clases hijas lo usarán
        pass

    def calcular_area(self):
        """
        Método abstracto. Las clases hijas deben implementar (sobrescribir)
        este método con su propia lógica de cálculo.
        """
        raise NotImplementedError("La clase hija debe implementar este método")

# 2. Herencia y Polimorfismo: Las clases hijas
class Circulo(FiguraGeometrica):
    """Calcula el área de un círculo."""
    
    # 3. Encapsulamiento: El constructor guarda los datos (atributos)
    def __init__(self, radio):
        super().__init__()
        self.radio = radio  # Atributo específico de Círculo

    # 4. Polimorfismo: Implementación específica del método
    def calcular_area(self):
        """Calcula el área usando la fórmula del círculo."""
        return pi * self.radio ** 2

class Triangulo(FiguraGeometrica):
    """Calcula el área de un triángulo."""
    def __init__(self, base, altura):
        super().__init__()
        self.base = base      # Atributo
        self.altura = altura  # Atributo

    def calcular_area(self):
        """Calcula el área usando la fórmula del triángulo."""
        return (self.base * self.altura) / 2

class Cuadrado(FiguraGeometrica):
    """Calcula el área de un cuadrado."""
    def __init__(self, lado):
        super().__init__()
        self.lado = lado  # Atributo

    def calcular_area(self):
        """Calcula el área usando la fórmula del cuadrado."""
        return self.lado ** 2

class Rectangulo(FiguraGeometrica):
    """Calcula el área de un rectángulo."""
    def __init__(self, base, altura):
        super().__init__()
        self.base = base
        self.altura = altura

    def calcular_area(self):
        """Calcula el área usando la fórmula del rectángulo."""
        return self.base * self.altura

# --- 5. El Menú Principal (Ahora usa Objetos) ---

def main():
    """Función principal que ejecuta el menú de la calculadora."""
    while True:
        print("\nCalculadora de Áreas Geométricas (Versión POO)")
        print("1. Círculo")
        print("2. Triángulo")
        print("3. Cuadrado")
        print("4. Rectángulo")
        print("5. Salir")

        opcion = input("¿Qué figura deseas calcular? ")
        
        figura_actual = None # Variable para guardar nuestro objeto

        match opcion:
            case "1":
                try:
                    radio = float(input("Introduce el radio del círculo: "))
                    # Creamos una INSTANCIA (objeto) de la clase Circulo
                    figura_actual = Circulo(radio)
                except ValueError:
                    print("Error: Introduce un número válido.")
                    continue
            
            case "2":
                try:
                    base = float(input("Introduce la base del triángulo: "))
                    altura = float(input("Introduce la altura del triángulo: "))
                    # Creamos una INSTANCIA (objeto) de la clase Triangulo
                    figura_actual = Triangulo(base, altura)
                except ValueError:
                    print("Error: Introduce un número válido.")
                    continue

            case "3":
                try:
                    lado = float(input("Introduce el lado del cuadrado: "))
                    # Creamos una INSTANCIA (objeto) de la clase Cuadrado
                    figura_actual = Cuadrado(lado)
                except ValueError:
                    print("Error: Introduce un número válido.")
                    continue

            case "4":
                try:
                    base = float(input("Introduce la base del rectángulo: "))
                    altura = float(input("Introduce la altura del rectángulo: "))
                    # Creamos una INSTANCIA (objeto) de la clase Rectangulo
                    figura_actual = Rectangulo(base, altura)
                except ValueError:
                    print("Error: Introduce un número válido.")
                    continue

            case "5":
                print("¡Hasta luego!")
                break
                
            case _:
                print("Opción no válida. Intenta nuevamente.")
                continue

        # Si se creó una figura válida, calculamos su área
        if figura_actual:
            # Aquí ocurre el Polimorfismo:
            # No importa si 'figura_actual' es Circulo o Triangulo,
            # .calcular_area() funcionará correctamente.
            area = figura_actual.calcular_area()
            # Usamos :.2f para formatear el resultado a 2 decimales
            print(f"Área del {figura_actual.__class__.__name__}: {area:.2f}")

# Aseguramos que el script se ejecute solo si es el principal
if __name__ == "__main__":
    main()
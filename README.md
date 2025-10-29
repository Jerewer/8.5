# Calculadora Geométrica con Polimorfismo

## Descripción del Proyecto

Este proyecto es una aplicación de consola que funciona como una calculadora de áreas geométricas, diseñada siguiendo estrictamente los principios de Programación Orientada a Objetos (POO). La aplicación demuestra conceptos fundamentales como abstracción, herencia y polimorfismo a través de un caso de estudio práctico y funcional.

## Características Principales

- **Interfaz de consola interactiva** para calcular áreas de figuras geométricas
- **Diseño POO puro** con clases abstractas y herencia
- **Polimorfismo** para tratar uniformemente diferentes tipos de figuras
- **Código académico** ideal para estudiantes de programación

## Figuras Soportadas

- **Círculo** - Calcula área usando radio
- **Triángulo** - Calcula área usando base y altura  
- **Cuadrado** - Calcula área usando lado
- **Rectángulo** - Calcula área usando base y altura

## Diseño Orientado a Objetos

### Diagrama UML

```
FiguraGeometrica (Abstracta)
       △
       │
       ├── Circulo
       ├── Triangulo  
       ├── Cuadrado
       └── Rectangulo
```

### Clases Principales

#### 1. `FiguraGeometrica` (Clase Abstracta)
- **Descripción**: Clase base que define la interfaz para todas las figuras
- **Atributos**: Ninguno
- **Métodos**:
  - `__init__(self)`: Constructor base
  - `calcular_area(self)`: Método abstracto (debe ser implementado por las clases hijas)

#### 2. `Circulo(FiguraGeometrica)`
- **Atributos**: `radio`
- **Métodos**:
  - `__init__(self, radio)`: Constructor que recibe el radio
  - `calcular_area(self)`: Calcula área usando π × radio²

#### 3. `Triangulo(FiguraGeometrica)`
- **Atributos**: `base`, `altura`
- **Métodos**:
  - `__init__(self, base, altura)`: Constructor que recibe base y altura
  - `calcular_area(self)`: Calcula área usando (base × altura) / 2

#### 4. `Cuadrado(FiguraGeometrica)`
- **Atributos**: `lado`
- **Métodos**:
  - `__init__(self, lado)`: Constructor que recibe el lado
  - `calcular_area(self)`: Calcula área usando lado²

#### 5. `Rectangulo(FiguraGeometrica)`
- **Atributos**: `base`, `altura`
- **Métodos**:
  - `__init__(self, base, altura)`: Constructor que recibe base y altura
  - `calcular_area(self)`: Calcula área usando base × altura

## Funcionalidades

### ¿Qué hace la aplicación?
1. Permite elegir entre diferentes figuras geométricas
2. Solicita las dimensiones necesarias para cada figura
3. Calcula y muestra el área de la figura seleccionada
4. Permite realizar múltiples cálculos hasta que el usuario decida salir

### Público Objetivo
- Estudiantes de programación aprendiendo POO
- Desarrolladores que quieren entender polimorfismo
- Personas interesadas en ejemplos prácticos de herencia

### Límites del Proyecto
- ❌ No calcula perímetros ni volúmenes
- ❌ No incluye figuras 3D complejas
- ❌ No tiene interfaz gráfica (solo consola)
- ❌ Solo calcula áreas de figuras básicas

## Conceptos POO Demostrados

- **Abstracción**: Clase base `FiguraGeometrica` define la interfaz común
- **Herencia**: Clases hijas heredan y especializan el comportamiento
- **Polimorfismo**: Todas las figuras responden al mismo método `calcular_area()`
- **Encapsulación**: Atributos protegidos en cada clase

## Instalación y Uso

1. Clona el repositorio
2. Ejecuta el archivo Python principal
3. Sigue las instrucciones en pantalla

```bash
python calculadora_geometrica.py
```

## Ejemplo de Uso

```
=== Calculadora Geométrica ===
1. Círculo
2. Triángulo
3. Cuadrado
4. Rectángulo
5. Salir

Selecciona una opción: 1
Ingresa el radio: 5
El área del círculo es: 78.54

¿Deseas calcular otra área? (s/n): s
```


## Estructura del Código

El proyecto está organizado en un solo archivo que contiene:
- Clase abstracta `FiguraGeometrica`
- Clases hijas para cada figura geométrica
- Función principal con menú interactivo
- Lógica de entrada/salida para el usuario


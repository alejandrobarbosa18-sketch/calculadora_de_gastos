# Calculadora de Gastos del Hogar

Aplicación de escritorio para registrar ingresos y gastos personales con interfaz gráfica moderna.

Este es mi primer proyecto en Python y GitHub. En él aplico variables, condicionales, funciones, ciclos, diccionarios y diseño de interfaces con CustomTkinter.

## Tecnologías
- Python 3.12
- CustomTkinter (interfaz gráfica)
- Tkinter Messagebox (mensajes de validación)
- Datetime (manejo de fechas)

## Cómo instalar
1. Tener [Python 3.12](https://www.python.org/downloads/) instalado
2. Clonar este repositorio
3. Instalar dependencias: `pip install customtkinter`
4. Ejecutar la aplicación:

## Cómo usar
La aplicación tiene tres opciones principales:

- **Registrar Ingreso**: permite ingresar fecha, monto, categoría (Salario, Freelance, Negocio, Ventas, Otros) y una descripción opcional.
- **Registrar Gasto**: mismo formato con categorías de gasto (Alimentación, Transporte, Vivienda, Entretenimiento, Suscripciones, Otros).
- **Ver Resumen**: muestra todos los registros organizados, el total de ingresos, el total de gastos y el balance final. El balance se muestra en azul si es positivo o en rojo si hay pérdida.

### Validaciones
- No se permiten montos vacíos, negativos ni con letras
- La fecha se genera automáticamente

## Autor
**Alejandro Barbosa**
Estudiante de Ingeniería de Sistemas — Universidad Central, Bogotá




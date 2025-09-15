# taller-seguimiento-1
seguimiento 1

Este repositorio contiene **dos aplicaciones gráficas desarrolladas en Python con Tkinter**. Cada programa muestra de forma práctica cómo trabajar con ventanas, menús, botones, cuadros de diálogo y eventos en interfaces gráficas de usuario.

## 🕹️ 1. Juego: Adivina el Número

### Descripción

Es un juego sencillo donde el usuario debe **adivinar un número secreto entre 1 y 100**. El programa genera el número de forma aleatoria y proporciona pistas para guiar al jugador:

* Si el número ingresado es más pequeño, se indica que el secreto es mayor.
* Si el número ingresado es más grande, se indica que el secreto es menor.
* Cuando el jugador acierta, aparece un mensaje de felicitación y el juego se reinicia automáticamente.

### Características

* Generación aleatoria del número secreto.
* Validación de entradas (evita errores si el usuario ingresa texto o números fuera del rango).
* Pistas dinámicas mediante cuadros de diálogo (`messagebox`).
* Menú de opciones con las funciones de **Reiniciar juego** y **Salir**.
* Interacción con la tecla **Enter** además del botón "Adivinar".
* Configuración de ícono personalizado (con manejo de error si no se encuentra el archivo).

Este programa es un buen ejemplo de cómo aplicar **condicionales, manejo de excepciones y eventos de teclado** en una aplicación gráfica.



## 🍲 2. Gestor de Recetas

### Descripción

Es una pequeña aplicación de escritorio para **gestionar recetas de cocina**. Permite almacenar, visualizar y eliminar recetas de manera sencilla a través de una interfaz gráfica.

Cada receta está formada por:

* Un **nombre**.
* Una lista de **ingredientes** (separados por comas).

### Características

* Uso de **programación orientada a objetos (POO)** para organizar la información:

  * Clase `Receta`: almacena nombre e ingredientes.
  * Clase `GestorRecetas`: administra la lista de recetas.
* Agregar recetas dinámicamente mediante formularios de entrada.
* Mostrar los ingredientes de una receta seleccionada.
* Eliminar recetas de la lista con confirmación visual.
* Interfaz gráfica con menús desplegables:

  * Menú **Archivo** (salir de la aplicación).
  * Menú **Ayuda** (información del programa y ventana "Acerca de").
* Manejo de errores y validación de datos para evitar entradas vacías.
* Configuración de ícono personalizado para la ventana principal.

Este programa demuestra cómo implementar un **CRUD básico (Crear, Leer, Eliminar)** usando Tkinter, además de integrar **POO** en el diseño de la aplicación.



## 🛠️ Requisitos

* Python 3.x
* Librería estándar de Tkinter (incluida en la mayoría de instalaciones de Python).


## 📚 Aprendizajes clave

* Creación de **interfaces gráficas** con Tkinter.
* Uso de **menús, botones, cuadros de texto, listas y diálogos**.
* Aplicación de **eventos de teclado y botones**.
* Manejo de errores y validaciones de entrada.
* Ejemplo de **programación estructurada** (Juego) vs **programación orientada a objetos** (Gestor de recetas).



# Aciertos de las preguntas abiertas
1/2

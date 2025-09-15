import tkinter as tk
from tkinter import messagebox
import random

# --- Funciones del Juego ---

icono="imagen.ico"

def adivinar(event=None):
    """Comprueba el número ingresado por el usuario."""
    # Hacemos referencia a la variable global para poder modificarla si es necesario,
    # aunque en esta función solo la leemos.
    global numero_secreto
    
    try:
        intento = int(entry_numero.get())
        entry_numero.delete(0, tk.END) # Limpia la caja de texto

        if intento < 1 or intento > 100:
            messagebox.showwarning("Advertencia", "El número debe estar entre 1 y 100")
        elif intento < numero_secreto:
            messagebox.showinfo("Pista", "El número secreto es mayor.")
        elif intento > numero_secreto:
            messagebox.showinfo("Pista", "El número secreto es menor.")
        else:
            messagebox.showinfo("¡Correcto!", f"¡Has adivinado el número {numero_secreto}!")
            reiniciar_juego() # Llama a reiniciar cuando se adivina
    except ValueError:
        messagebox.showerror("Error", "Por favor ingrese un número válido.")

def reiniciar_juego(mostrar_mensaje=True):
    """Reinicia el juego generando un nuevo número secreto."""
    global numero_secreto
    numero_secreto = random.randint(1, 100)
    entry_numero.delete(0, tk.END)
    if mostrar_mensaje:
        messagebox.showinfo("Juego reiniciado", "Se ha generado un nuevo número secreto.")

# --- Configuración de la Ventana Principal ---
ventana = tk.Tk()
ventana.title("Juego: Adivina el número (Versión sin clase)")
ventana.geometry("300x200")

# --- Configuración del Icono ---
try:
    ventana.iconbitmap(icono)
except tk.TclError:
    print(f"Advertencia: No se pudo encontrar el archivo de icono '{icono}'.")

# --- Creación del Menú ---
barra_menu = tk.Menu(ventana)
ventana.config(menu=barra_menu)

menu_juego = tk.Menu(barra_menu, tearoff=0)
barra_menu.add_cascade(label="Juego", menu=menu_juego)
menu_juego.add_command(label="Reiniciar", command=reiniciar_juego)
menu_juego.add_separator()
menu_juego.add_command(label="Salir", command=ventana.quit)

# --- Creación de los Widgets ---
label = tk.Label(ventana, text="Adivina un número entre 1 y 100:")
label.pack(pady=10)

# Definimos el widget de entrada como una variable que las funciones pueden alcanzar
entry_numero = tk.Entry(ventana)
entry_numero.pack(pady=5)
entry_numero.bind("<Return>", adivinar) # Vincular la tecla Enter

btn_adivinar = tk.Button(ventana, text="Adivinar", command=adivinar)
btn_adivinar.pack(pady=10)

# --- Inicio del Juego ---
reiniciar_juego(mostrar_mensaje=False) # Inicia el juego por primera vez sin mensaje
ventana.mainloop()

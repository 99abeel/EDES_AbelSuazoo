import tkinter as tk

# --- Funciones con ventana animada de resultado ---

def mostrar_resultado(titulo, mensaje):
    popup = tk.Toplevel(ventana)
    popup.title(titulo)
    popup.geometry("260x160")
    popup.config(bg="white")
    popup.attributes("-alpha", 0.0)  # inicio transparente

    tk.Label(popup, text=titulo, font=("Poppins", 14, "bold"), bg="white").pack(pady=8)
    msg = tk.Message(popup, text=mensaje, font=("Poppins", 12), bg="white", fg="#333", width=240)
    msg.pack(pady=5)


    btn = tk.Button(popup, text="Cerrar", command=lambda: cerrar_suave(popup),
                    bg="#4B8AC9", fg="white", font=("Poppins", 11), bd=0, relief="flat", width=10)
    btn.pack(pady=10)

    aparecer_suave(popup)  # animación de aparición

def aparecer_suave(vent, alpha=0.0):
    if alpha <= 1:
        vent.attributes("-alpha", alpha)
        vent.after(15, lambda: aparecer_suave(vent, alpha + 0.05))

def cerrar_suave(vent, alpha=1.0):
    if alpha >= 0:
        vent.attributes("-alpha", alpha)
        vent.after(15, lambda: cerrar_suave(vent, alpha - 0.05))
    else:
        vent.destroy()

# --- Acciones principales ---

def convertir_temperatura():
    try:
        celsius = float(entry_valor.get())
        fahrenheit = (celsius * 9/5) + 32
        mostrar_resultado("Conversión", f"{celsius} °C = {fahrenheit:.2f} °F")
        entry_valor.delete(0, tk.END)
    except ValueError:
        mostrar_resultado("Error", "Introduce un número válido.")

def tabla_multiplicar():
    try:
        numero = int(entry_valor.get())
        resultado = "\n".join([f"{numero} x {i} = {numero*i}" for i in range(1, 11)])
        mostrar_resultado("Tabla", resultado)
        entry_valor.delete(0, tk.END)
    except ValueError:
        mostrar_resultado("Error", "Introduce un número entero válido.")

# --- Interfaz gráfica ---

ventana = tk.Tk()
ventana.title("Conversión y Tablas")
ventana.geometry("430x370")
ventana.config(bg="#DDE7F2")
ventana.resizable(False, False)

card = tk.Frame(ventana, bg="white")
card.place(relx=0.5, rely=0.53, anchor="center", width=360, height=300)

titulo = tk.Label(card, text="MENÚ PRINCIPAL", font=("Poppins", 18, "bold"), bg="white", fg="#4B4B4B")
titulo.pack(pady=10)

entry_valor = tk.Entry(card, width=12, font=("Poppins", 12), relief="solid", bd=1)
entry_valor.pack(pady=8)

def estilo_boton(btn):
    btn.config(width=20, height=2, font=("Poppins", 12, "bold"), bd=0, cursor="hand2",
               bg="#4B8AC9", fg="white", activebackground="#376FA3")

# Botones grandes en lugar de texto
btn_temp = tk.Button(card, text="Convertir Temperatura", command=convertir_temperatura)
estilo_boton(btn_temp)
btn_temp.pack(pady=6)

btn_tabla = tk.Button(card, text="Mostrar Tabla de Multiplicar", command=tabla_multiplicar)
estilo_boton(btn_tabla)
btn_tabla.pack(pady=6)

btn_salir = tk.Button(card, text="Salir", command=ventana.destroy)
btn_salir.config(bg="#D9534F", fg="white", activebackground="#B0403D",
                 width=20, height=2, font=("Poppins", 12, "bold"), bd=0, cursor="hand2")
btn_salir.pack(pady=10)

ventana.mainloop()

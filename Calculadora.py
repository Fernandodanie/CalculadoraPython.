import tkinter as tk
from tkinter import ttk, messagebox

# Función para centrar cualquier ventana
def centrar_ventana(ventana, ancho, alto):
    ventana.update_idletasks()
    x = (ventana.winfo_screenwidth() // 2) - (ancho // 2)
    y = (ventana.winfo_screenheight() // 2) - (alto // 2)
    ventana.geometry(f"{ancho}x{alto}+{x}+{y}")

# Ventana de resultado
def mostrar_resultado(resultado, operacion="Resultado"):
    ventana_resultado = tk.Toplevel()
    ventana_resultado.title(operacion)
    ventana_resultado.configure(bg="#f5f5dc")
    centrar_ventana(ventana_resultado, 250, 120)

    etiqueta = tk.Label(
        ventana_resultado,
        text=f"{operacion}: {resultado}",
        font=("Arial", 14),
        bg="#f5f5dc"
    )
    etiqueta.pack(pady=20)

# Funciones de operaciones
def abrir_suma():
    ventana_op = tk.Toplevel()
    ventana_op.title("Suma")
    ventana_op.configure(bg="#f5f5dc")
    centrar_ventana(ventana_op, 320, 200)

    tk.Label(ventana_op, text="Valor 1:", bg="#f5f5dc").pack(pady=5)
    entry1 = ttk.Entry(ventana_op)
    entry1.pack(pady=5)

    tk.Label(ventana_op, text="Valor 2:", bg="#f5f5dc").pack(pady=5)
    entry2 = ttk.Entry(ventana_op)
    entry2.pack(pady=5)

    def calcular():
        try:
            resultado = float(entry1.get()) + float(entry2.get())
            ventana_op.destroy()
            mostrar_resultado(resultado, "Suma")
        except:
            messagebox.showerror("Error", "Ingrese valores numéricos válidos")

    ttk.Button(ventana_op, text="Calcular", command=calcular).pack(pady=10)

def abrir_resta():
    ventana_op = tk.Toplevel()
    ventana_op.title("Resta")
    ventana_op.configure(bg="#f5f5dc")
    centrar_ventana(ventana_op, 320, 200)

    tk.Label(ventana_op, text="Valor 1:", bg="#f5f5dc").pack(pady=5)
    entry1 = ttk.Entry(ventana_op)
    entry1.pack(pady=5)

    tk.Label(ventana_op, text="Valor 2:", bg="#f5f5dc").pack(pady=5)
    entry2 = ttk.Entry(ventana_op)
    entry2.pack(pady=5)

    def calcular():
        try:
            resultado = float(entry1.get()) - float(entry2.get())
            ventana_op.destroy()
            mostrar_resultado(resultado, "Resta")
        except:
            messagebox.showerror("Error", "Ingrese valores numéricos válidos")

    ttk.Button(ventana_op, text="Calcular", command=calcular).pack(pady=10)

def abrir_multiplicacion():
    ventana_op = tk.Toplevel()
    ventana_op.title("Multiplicación")
    ventana_op.configure(bg="#f5f5dc")
    centrar_ventana(ventana_op, 320, 200)

    tk.Label(ventana_op, text="Valor 1:", bg="#f5f5dc").pack(pady=5)
    entry1 = ttk.Entry(ventana_op)
    entry1.pack(pady=5)

    tk.Label(ventana_op, text="Valor 2:", bg="#f5f5dc").pack(pady=5)
    entry2 = ttk.Entry(ventana_op)
    entry2.pack(pady=5)

    def calcular():
        try:
            resultado = float(entry1.get()) * float(entry2.get())
            ventana_op.destroy()
            mostrar_resultado(resultado, "Multiplicación")
        except:
            messagebox.showerror("Error", "Ingrese valores numéricos válidos")

    ttk.Button(ventana_op, text="Calcular", command=calcular).pack(pady=10)

def abrir_division():
    ventana_op = tk.Toplevel()
    ventana_op.title("División")
    ventana_op.configure(bg="#f5f5dc")
    centrar_ventana(ventana_op, 320, 220)

    tk.Label(ventana_op, text="Valor 1:", bg="#f5f5dc").pack(pady=5)
    entry1 = ttk.Entry(ventana_op)
    entry1.pack(pady=5)

    tk.Label(ventana_op, text="Valor 2:", bg="#f5f5dc").pack(pady=5)
    entry2 = ttk.Entry(ventana_op)
    entry2.pack(pady=5)

    def calcular():
        try:
            a = float(entry1.get())
            b = float(entry2.get())
            if b == 0:
                messagebox.showerror("Error", "No se puede dividir entre 0")
                return
            resultado = a / b
            ventana_op.destroy()
            mostrar_resultado(resultado, "División")
        except:
            messagebox.showerror("Error", "Ingrese valores numéricos válidos")

    ttk.Button(ventana_op, text="Calcular", command=calcular).pack(pady=10)

# Ventana principal
ventana = tk.Tk()
ventana.title("Calculadora")
ventana.configure(bg="#f5f5dc")
centrar_ventana(ventana, 260, 360)

frame = tk.Frame(ventana, bg="#f5f5dc")
frame.pack(expand=True, fill="both", padx=20, pady=20)

colores = ["#f5deb3", "#deb887", "#d2b48c", "#e6d8ad", "#f0e68c", "#fffacd"]
simbolos = ["+", "-", "*", "/", "%", "^"]
acciones = [abrir_suma, abrir_resta, abrir_multiplicacion, abrir_division, None, None]

for i in range(3):
    for j in range(2):
        idx = i*2 + j
        boton = tk.Button(
            frame,
            text=simbolos[idx],
            bg=colores[idx],
            font=("Arial", 18, "bold"),
            width=5,
            height=2,
            command=acciones[idx] if acciones[idx] else None
        )
        boton.grid(row=i, column=j, padx=10, pady=10)

ventana.mainloop()

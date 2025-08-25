import tkinter as tk
from tkinter import ttk

def centrar_ventana(ventana, ancho, alto):
    ventana.update_idletasks()
    x = (ventana.winfo_screenwidth() // 2) - (ancho // 2)
    y = (ventana.winfo_screenheight() // 2) - (alto // 2)
    ventana.geometry(f"{ancho}x{alto}+{x}+{y}")

def mostrar_resultado(resultado):
    ventana_resultado = tk.Toplevel()
    ventana_resultado.title("Resultado")
    ventana_resultado.configure(bg="#f5f5dc")
    centrar_ventana(ventana_resultado, 250, 120)

    etiqueta = tk.Label(
        ventana_resultado,
        text=f"Resultado: {resultado}",
        font=("Arial", 14),
        bg="#f5f5dc"
    )
    etiqueta.pack(pady=20)

def abrir_suma():
    ventana_suma = tk.Toplevel()
    ventana_suma.title("Suma")
    ventana_suma.configure(bg="#f5f5dc")
    centrar_ventana(ventana_suma, 320, 200)

    tk.Label(ventana_suma, text="Valor 1:", bg="#f5f5dc").pack(pady=5)
    entrada1 = ttk.Entry(ventana_suma)
    entrada1.pack(pady=5)

    tk.Label(ventana_suma, text="Valor 2:", bg="#f5f5dc").pack(pady=5)
    entrada2 = ttk.Entry(ventana_suma)
    entrada2.pack(pady=5)

    def calcular():
        try:
            resultado = float(entrada1.get()) + float(entrada2.get())
            ventana_suma.destroy()
            mostrar_resultado(resultado)
        except:
            mostrar_resultado("Error")

    ttk.Button(ventana_suma, text="Calcular", command=calcular).pack(pady=10)

def abrir_resta():
    ventana_resta = tk.Toplevel()
    ventana_resta.title("Resta")
    ventana_resta.configure(bg="#f5f5dc")
    centrar_ventana(ventana_resta, 320, 200)

    tk.Label(ventana_resta, text="Valor 1:", bg="#f5f5dc").pack(pady=5)
    entrada1 = ttk.Entry(ventana_resta)
    entrada1.pack(pady=5)

    tk.Label(ventana_resta, text="Valor 2:", bg="#f5f5dc").pack(pady=5)
    entrada2 = ttk.Entry(ventana_resta)
    entrada2.pack(pady=5)

    def calcular():
        try:
            resultado = float(entrada1.get()) - float(entrada2.get())
            ventana_resta.destroy()
            mostrar_resultado(resultado)
        except:
            mostrar_resultado("Error")

    ttk.Button(ventana_resta, text="Calcular", command=calcular).pack(pady=10)

def abrir_multiplicacion():
    ventana_multi = tk.Toplevel()
    ventana_multi.title("Multiplicación")
    ventana_multi.configure(bg="#f5f5dc")
    centrar_ventana(ventana_multi, 320, 200)

    tk.Label(ventana_multi, text="Valor 1:", bg="#f5f5dc").pack(pady=5)
    entrada1 = ttk.Entry(ventana_multi)
    entrada1.pack(pady=5)

    tk.Label(ventana_multi, text="Valor 2:", bg="#f5f5dc").pack(pady=5)
    entrada2 = ttk.Entry(ventana_multi)
    entrada2.pack(pady=5)

    def calcular():
        try:
            resultado = float(entrada1.get()) * float(entrada2.get())
            ventana_multi.destroy()
            mostrar_resultado(resultado)
        except:
            mostrar_resultado("Error")

    ttk.Button(ventana_multi, text="Calcular", command=calcular).pack(pady=10)

ventana = tk.Tk()
ventana.title("Calculadora")
ventana.configure(bg="#f5f5dc")
centrar_ventana(ventana, 260, 360)

frame = tk.Frame(ventana, bg="#f5f5dc")
frame.pack(expand=True, fill="both", padx=20, pady=20)

colores = ["#f5deb3", "#deb887", "#d2b48c", "#e6d8ad", "#f0e68c", "#fffacd"]
simbolos = ["+", "-", "*", "/", "%", "^"]
acciones = [abrir_suma, abrir_resta, abrir_multiplicacion, None, None, None]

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

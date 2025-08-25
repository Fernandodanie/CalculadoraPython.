import tkinter as tk

def centrar_ventana(ventana, ancho, alto):
    ventana.update_idletasks()
    x = (ventana.winfo_screenwidth() // 2) - (ancho // 2)
    y = (ventana.winfo_screenheight() // 2) - (alto // 2)
    ventana.geometry(f"{ancho}x{alto}+{x}+{y}")

def abrir_suma():
    ventana_suma = tk.Toplevel(ventana)
    ventana_suma.title("Suma")
    ventana_suma.configure(bg="#fce9c9")
    centrar_ventana(ventana_suma, 280, 220)  # un poco más alta

    tk.Label(ventana_suma, text="Número 1:", bg="#fce9c9", font=("Arial", 12)).pack(pady=5)
    entrada1 = tk.Entry(ventana_suma, font=("Arial", 12))
    entrada1.pack(pady=5)

    tk.Label(ventana_suma, text="Número 2:", bg="#fce9c9", font=("Arial", 12)).pack(pady=5)
    entrada2 = tk.Entry(ventana_suma, font=("Arial", 12))
    entrada2.pack(pady=5)

    def calcular():
        try:
            n1 = float(entrada1.get())
            n2 = float(entrada2.get())
            resultado = n1 + n2
            ventana_suma.destroy()
            mostrar_resultado(resultado)
        except ValueError:
            ventana_suma.destroy()
            mostrar_resultado("Error: valores inválidos")

    tk.Button(
        ventana_suma, text="Calcular", command=calcular,
        bg="#f4a261", fg="white", font=("Arial", 14, "bold"),
        width=12, height=2
    ).pack(pady=10)

def mostrar_resultado(resultado):
    ventana_res = tk.Toplevel(ventana)
    ventana_res.title("Resultado")
    ventana_res.configure(bg="#f1c973")
    centrar_ventana(ventana_res, 260, 140)

    tk.Label(ventana_res, text=f"Resultado: {resultado}", font=("Arial", 14), bg="#f1c973").pack(pady=15)
    tk.Button(ventana_res, text="Cerrar", command=ventana_res.destroy,
              bg="#2a9d8f", fg="white", font=("Arial", 12, "bold"),
              width=10, height=1).pack()

ventana = tk.Tk()
ventana.title("Calculadora Git")
ventana.configure(bg="#f5f5dc")
centrar_ventana(ventana, 260, 320)

panel = tk.Frame(ventana, bg="#f5f5dc")
panel.place(relx=0.5, rely=0.5, anchor="center")

botones = [
    ("+", abrir_suma, "#fdf5e6"),
    ("-", lambda: print("-"), "#fce9c9"),
    ("*", lambda: print("*"), "#fae1b5"),
    ("/", lambda: print("/"), "#f7dca0"),
    ("%", lambda: print("%"), "#f4d38c"),
    ("^", lambda: print("^"), "#f1c973")
]

for i, (texto, funcion, color) in enumerate(botones):
    fila = i % 3
    columna = i // 3
    tk.Button(panel, text=texto, command=funcion,
              width=6, height=2, bg=color, fg="#000000",
              font=("Arial", 16), bd=3, relief="raised").grid(row=fila, column=columna, padx=5, pady=5)

ventana.mainloop()

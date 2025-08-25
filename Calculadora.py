import tkinter as tk

def suma(): print("+")
def resta(): print("-")
def multiplicacion(): print("*")
def division(): print("/")
def porcentaje(): print("%")
def potencia(): print("^")

ventana = tk.Tk()
ventana.title("Calculadora Git")
ventana.configure(bg="#f5f5dc")
ventana.geometry("250x300")

panel = tk.Frame(ventana, bg="#f5f5dc")
panel.place(relx=0.5, rely=0.5, anchor="center")

botones = [
    ("+", suma, "#fdf5e6"),
    ("-", resta, "#fce9c9"),
    ("*", multiplicacion, "#fae1b5"),
    ("/", division, "#f7dca0"),
    ("%", porcentaje, "#f4d38c"),
    ("^", potencia, "#f1c973")
]

for i, (texto, funcion, color) in enumerate(botones):
    fila = i % 3
    columna = i // 3
    tk.Button(panel, text=texto, command=funcion,
              width=6, height=2, bg=color, fg="#000000",
              font=("Arial", 16), bd=3, relief="raised").grid(row=fila, column=columna, padx=5, pady=5)

ventana.mainloop()

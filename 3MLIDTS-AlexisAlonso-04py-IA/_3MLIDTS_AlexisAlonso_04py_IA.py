import tkinter as tk
from tkinter import messagebox

# ----------------------------
# COLORES Y FUENTES
# ----------------------------
BG_COLOR = "#f5f6fa"
FRAME_COLOR = "#ffffff"
BORDER_COLOR = "#dcdde1"
TEXT_COLOR = "#2f3640"
ENTRY_BG = "#f0f0f0"
ENTRY_FG = "#000000"
BTN_BG = "#4a90e2"
BTN_HOVER = "#357ABD"
FONT_TITLE = ("Segoe UI", 18, "bold")
FONT_LABEL = ("Segoe UI", 11)
FONT_ENTRY = ("Segoe UI", 11)
FONT_BTN = ("Segoe UI", 11, "bold")

# ----------------------------
# FUNCIONES
# ----------------------------
def limpiar_campos():
    tbNombre.delete(0, tk.END)
    tbApellidos.delete(0, tk.END)
    tbEdad.delete(0, tk.END)
    tbEstatura.delete(0, tk.END)
    tbTelefono.delete(0, tk.END)
    var_genero.set(0)

def borrar_fun():
    limpiar_campos()

def guardar_valores():
    nombres = tbNombre.get()
    apellidos = tbApellidos.get()
    edad = tbEdad.get()
    estatura = tbEstatura.get()
    telefono = tbTelefono.get()

    genero = ""
    if var_genero.get() == 1:
        genero = "Hombre"
    elif var_genero.get() == 2:
        genero = "Mujer"

    datos = (
        f"Nombres: {nombres}\n"
        f"Apellidos: {apellidos}\n"
        f"Edad: {edad} anios\n"
        f"Estatura: {estatura}\n"
        f"Telefono: {telefono}\n"
        f"Genero: {genero}"
    )

    with open("302024Datos.txt", "a", encoding="utf-8") as archivo:
        archivo.write(datos + "\n\n")

    messagebox.showinfo("Informacion", "Datos guardados con exito:\n\n" + datos)
    limpiar_campos()

def on_enter(e):
    e.widget.config(bg=BTN_HOVER)

def on_leave(e):
    e.widget.config(bg=BTN_BG)

# ----------------------------
# VENTANA PRINCIPAL
# ----------------------------
ventana = tk.Tk()
ventana.title("Formulario de Registro")
ventana.geometry("500x600")
ventana.configure(bg=BG_COLOR)
ventana.resizable(False, False)

ventana.update_idletasks()
x = (ventana.winfo_screenwidth() // 2) - (500 // 2)
y = (ventana.winfo_screenheight() // 2) - (600 // 2)
ventana.geometry(f"500x600+{x}+{y}")

titulo = tk.Label(ventana, text="Formulario de Registro", font=FONT_TITLE, bg=BG_COLOR, fg=TEXT_COLOR)
titulo.pack(pady=15)

frame = tk.Frame(ventana, bg=FRAME_COLOR, highlightbackground=BORDER_COLOR, highlightthickness=2)
frame.pack(padx=20, pady=10, fill="both", expand=True)

def crear_campo(texto):
    lbl = tk.Label(frame, text=texto, font=FONT_LABEL, bg=FRAME_COLOR, fg=TEXT_COLOR, anchor="w")
    lbl.pack(padx=20, pady=(12, 2), fill="x")
    entry = tk.Entry(frame, font=FONT_ENTRY, bg=ENTRY_BG, fg=ENTRY_FG,
                     insertbackground="black", relief="flat", justify="center")
    entry.pack(padx=20, pady=(0, 5), fill="x")
    return entry

tbNombre = crear_campo("Nombres:")
tbApellidos = crear_campo("Apellidos:")
tbTelefono = crear_campo("Telefono:")
tbEdad = crear_campo("Edad:")
tbEstatura = crear_campo("Estatura:")

lbGenero = tk.Label(frame, text="Genero:", font=FONT_LABEL, bg=FRAME_COLOR, fg=TEXT_COLOR, anchor="w")
lbGenero.pack(padx=20, pady=(12, 2), fill="x")

var_genero = tk.IntVar()
frame_genero = tk.Frame(frame, bg=FRAME_COLOR)
frame_genero.pack(pady=5)

rbHombre = tk.Radiobutton(frame_genero, text="Hombre", variable=var_genero, value=1,
                          font=FONT_LABEL, bg=FRAME_COLOR, fg=TEXT_COLOR, selectcolor=FRAME_COLOR)
rbHombre.pack(side="left", padx=10)
rbMujer = tk.Radiobutton(frame_genero, text="Mujer", variable=var_genero, value=2,
                         font=FONT_LABEL, bg=FRAME_COLOR, fg=TEXT_COLOR, selectcolor=FRAME_COLOR)
rbMujer.pack(side="left", padx=10)

frame_botones = tk.Frame(ventana, bg=BG_COLOR)
frame_botones.pack(pady=20)

btnBorrar = tk.Button(frame_botones, text="Borrar valores", command=borrar_fun,
                      bg=BTN_BG, fg="white", font=FONT_BTN, width=14, relief="flat", bd=0)
btnBorrar.grid(row=0, column=0, padx=15)
btnBorrar.bind("<Enter>", on_enter)
btnBorrar.bind("<Leave>", on_leave)

btnGuardar = tk.Button(frame_botones, text="Guardar", command=guardar_valores,
                       bg=BTN_BG, fg="white", font=FONT_BTN, width=14, relief="flat", bd=0)
btnGuardar.grid(row=0, column=1, padx=15)
btnGuardar.bind("<Enter>", on_enter)
btnGuardar.bind("<Leave>", on_leave)

ventana.mainloop()
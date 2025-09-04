import tkinter as tk

ventana = tk.Tk()
ventana.title("Calculadora")
ventana.geometry("800x600")

etiqueta = tk.Label(ventana, text="CALCULADORA DE 2 ENTEROS: ", font = ("Comic Sans MS", 20, "bold"))
etiqueta.pack(pady = 5)

etiqueta2 = tk.Label(ventana, text="Número 1: ", font = ("Arial",20, "bold"))
etiqueta2.pack(pady = 5)
entrada1 = tk.Entry(ventana)
entrada1.pack(pady = 5)

etiqueta3 = tk.Label(ventana, text="Número 2: ", font = ("Arial",20, "bold"))
etiqueta3.pack(pady = 5)
entrada2 = tk.Entry(ventana)
entrada2.pack(pady = 5)

def sumar():
    n1 = int(entrada1.get())
    n2 = int(entrada2.get())
    suma = n1 + n2
    etiqueta.config(text = f"Resultado: {suma}", font = ("Comic Sans MS", 20, "bold" ))

def restar():
    n1 = int(entrada1.get())
    n2 = int(entrada2.get())
    resta = n1 - n2
    etiqueta.config(text = f"Resultado: {resta}", font = ("Comic Sans MS", 20, "bold" ))

def multiplicar():
    n1 = int(entrada1.get())
    n2 = int(entrada2.get())
    product = n1 * n2
    etiqueta.config(text = f"Resultado: {product}", font = ("Comic Sans MS", 20, "bold"))

def dividir():
    n1 = int(entrada1.get())
    n2 = int(entrada2.get())
    if n2 == 0:
        etiqueta.config(text= "No se puede dividir entre 0")
    else:
        etiqueta.config(text = f"Resultado: {n1 / n2}")

def limpiar():
    entrada1.delete(0, tk.END)
    entrada2.delete(0, tk.END)
    etiqueta.config(text = "CALCULADORA DE 2 ENTEROS: ")


boton_suma = tk.Button(ventana, text = "SUMA", command = sumar)
boton_suma.pack(pady = 5)
boton_restar = tk.Button(ventana, text = "RESTAR", command = restar)
boton_restar.pack(pady = 5)
boton_multiplicar = tk.Button(ventana, text = "MULTIPLICAR", command = multiplicar)
boton_multiplicar.pack(pady = 5)
boton_dividir = tk.Button(ventana, text = "DIVIDIR", command = dividir)
boton_dividir.pack(pady = 5)
boton_limpiar = tk.Button(ventana, text = "LIMPIAR", command = limpiar)
boton_limpiar.pack(pady = 5)
boton_salir = tk.Button(ventana, text = "Salir", command = ventana.quit)
boton_salir.pack(pady = 5)
ventana.mainloop()
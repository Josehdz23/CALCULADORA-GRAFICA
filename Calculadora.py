import tkinter as tk

ventana = tk.Tk()
ventana.title("Calculadora")
ventana.geometry("800x600")

etiqueta = tk.Label(ventana, text="CALCULADORA DE 2 ENTEROS: ")
etiqueta.pack(pady = 5)

etiqueta2 = tk.Label(ventana, text="Número 1: ")
etiqueta2.pack(pady = 5)
entrada1 = tk.Entry(ventana)
entrada1.pack(pady = 5)

etiqueta3 = tk.Label(ventana, text="Número 2: ")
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
        etiqueta.config(text= "")

boton_suma = tk.Button(ventana, text = "SUMA", command = sumar)
boton_suma.pack(pady = 5)

ventana.mainloop()
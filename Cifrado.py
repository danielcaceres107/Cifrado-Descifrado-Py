import tkinter as tk
from tkinter import ttk, font

class DataTransmissionApp:
    def __init__(self, root):
        self.root = root
        self.root.geometry("600x500")
        self.root.title("DATA TRANSMISSION")
        self.root.resizable(True, True)
        self.root.config(background="#7E8D8D")

        self.fuente_title = font.Font(family="Roboto", size=12, weight="bold")

        self.setup_ui()

    def setup_ui(self):
        # Frame principal
        formulario_frame = tk.Frame(self.root, bg="#7E8D8D")
        formulario_frame.pack(fill="both", expand=True)

        # Scrollbar y canvas
        scrollbar = ttk.Scrollbar(formulario_frame)
        scrollbar.pack(side="right", fill="y")

        canvas = tk.Canvas(formulario_frame, bg="#939494", yscrollcommand=scrollbar.set)
        canvas.pack(side="left", fill="both", expand=True)
        scrollbar.config(command=canvas.yview)

        canvas.bind("<Configure>", lambda e: canvas.configure(scrollregion=canvas.bbox("all")))

        # Notebook
        self.notebook = ttk.Notebook(canvas, width=650, height=750)
        self.notebook.pack(padx=1)

        self.page_info = self.crear_info_page()
        self.page_cifrar = self.crear_cifrar_page()
        self.page_descifrar = self.crear_descifrar_page()

        self.notebook.add(self.page_info, text="Info")
        self.notebook.add(self.page_cifrar, text="Cifrar")
        self.notebook.add(self.page_descifrar, text="Descifrar")

    def crear_info_page(self):
        page = tk.Frame(self.notebook, bg="#939494")

        tk.Label(page, text="DATA TRANSMISSION", font=self.fuente_title, bg="#5C6262", fg="white", width=65, height=4).pack(pady=(0,10))
        tk.Label(page, text="NOMBRES:", bg="#939494", fg="white", font=("Roboto", 12)).pack(pady=10)
        tk.Label(page, text="Daniel Felipe", bg="#939494", fg="white", font=("Ahroni", 23)).pack(pady=10)

        tk.Label(page, text="APELLIDOS:", bg="#939494", fg="white", font=("Roboto", 12)).pack(pady=10)
        tk.Label(page, text="Bernal Lopez", bg="#939494", fg="white", font=("Ahroni", 23)).pack(pady=10)

        boton_frame = tk.Frame(page, bg="#939494")
        boton_frame.pack(pady=20)

        tk.Button(boton_frame, text="Cifrar", command=lambda: self.notebook.select(1), bg="#7E8D8D", fg="black", font=self.fuente_title, width=15).pack(side="left", padx=10)
        tk.Button(boton_frame, text="Descifrar", command=lambda: self.notebook.select(2), bg="#7E8D8D", fg="black", font=self.fuente_title, width=15).pack(side="left", padx=10)

        return page

    def crear_cifrar_page(self):
        page = tk.Frame(self.notebook, bg="#939494")

        tk.Label(page, text="CIFRAR", font=self.fuente_title, bg="#5C6262", fg="white", width=65, height=4).pack(pady=(0,10))

        tk.Button(page, text="←", command=self.ir_a_pagina_anterior, bg="#7E8D8D", fg="black", font=self.fuente_title).pack(side="left", anchor="nw")
        tk.Button(page, text="→", command=self.ir_a_pagina_siguiente, bg="#7E8D8D", fg="black", font=self.fuente_title).pack(side="right", anchor="nw")

        tk.Label(page, text="Ingresar numero de 6 digitos:", bg="#939494", fg="white", font=("Roboto", 12)).pack()
        self.entry_cifrar = tk.Entry(page, width=40, font=("Roboto", 12))
        self.entry_cifrar.pack(pady=10)

        tk.Button(page, text="Cifrar", command=self.cifrar, bg="#7E8D8D", fg="black", font=self.fuente_title).pack(pady=30)

        tk.Label(page, text="Numero Cifrado:", bg="#939494", fg="white", font=("Roboto", 12)).pack(pady=10)

        self.resultado_cifrado = tk.Label(page, text="", font=("Ahroni", 23))

        return page

    def crear_descifrar_page(self):
        page = tk.Frame(self.notebook, bg="#939494")

        tk.Label(page, text="DESCIFRAR CODIGO", font=self.fuente_title, bg="#5C6262", fg="white", width=65, height=4).pack(pady=(0,10))

        tk.Button(page, text="←", command=self.ir_a_pagina_anterior, bg="#7E8D8D", fg="black", font=self.fuente_title).pack(side="left", anchor="nw")

        tk.Label(page, text="Ingresar numero cifrado:", bg="#939494", fg="white", font=("Roboto", 12)).pack(padx=(0,30))
        self.entry_descifrar = tk.Entry(page, width=40, font=("Roboto", 12))
        self.entry_descifrar.pack(padx=(0,30), pady=10)

        tk.Button(page, text="Descifrar", command=self.descifrar, bg="#7E8D8D", fg="black", font=self.fuente_title).pack(padx=(0,30), pady=30)

        tk.Label(page, text="Numero Descifrado:", bg="#939494", fg="white", font=("Roboto", 12)).pack(padx=(0,30), pady=20)

        self.resultado_descifrado = tk.Label(page, text="", font=("Ahroni", 23))

        return page

    def ir_a_pagina_siguiente(self):
        index = self.notebook.index(self.notebook.select())
        self.notebook.select(min(index + 1, self.notebook.index('end') - 1))

    def ir_a_pagina_anterior(self):
        index = self.notebook.index(self.notebook.select())
        self.notebook.select(max(0, index - 1))

    def cifrar(self):
        numero = self.entry_cifrar.get()
        if not numero.isdigit() or len(numero) != 6:
            self.resultado_cifrado.config(text="Datos inválidos")
            return

        cifrado = [(int(d) + 7) % 10 for d in numero]
        cifrado[0], cifrado[2] = cifrado[2], cifrado[0]
        cifrado[1], cifrado[3] = cifrado[3], cifrado[1]
        cifrado[4], cifrado[5] = cifrado[5], cifrado[4]

        resultado = ''.join(map(str, cifrado))
        self.resultado_cifrado.config(text=resultado)
        self.resultado_cifrado.pack(pady=20)

    def descifrar(self):
        numero = self.entry_descifrar.get()
        if not numero.isdigit() or len(numero) != 6:
            self.resultado_descifrado.config(text="Datos inválidos")
            return

        mapa_descifrado = {0: 3, 1: 4, 2: 5, 3: 6, 4: 7, 5: 8, 6: 9, 7: 0, 8: 1, 9: 2}
        lista = list(numero)

        lista[0], lista[2] = lista[2], lista[0]
        lista[1], lista[3] = lista[3], lista[1]
        lista[4], lista[5] = lista[5], lista[4]

        resultado = ''.join(str(mapa_descifrado[int(d)]) for d in lista)
        self.resultado_descifrado.config(text=resultado)
        self.resultado_descifrado.pack(padx=(0,30))


if __name__ == "__main__":
    root = tk.Tk()
    app = DataTransmissionApp(root)
    root.mainloop()

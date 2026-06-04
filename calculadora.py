# ============================================================
# CALCULADORA DE GASTOS DEL HOGAR
# Autor: Alejandro Barbosa
# Fecha: 2026
# Descripción: Aplicación para registrar ingresos y gastos
# ============================================================

import customtkinter as ctk
from datetime import date
from tkinter import messagebox

ingresos = []
gastos   = []

def registrar_ingreso():
    ventana_ingreso = ctk.CTkToplevel()
    ventana_ingreso.title("Registrar Ingreso")
    ventana_ingreso.geometry("420x520")
    ventana_ingreso.resizable(False, False)
    ventana_ingreso.grab_set()

    ctk.CTkLabel(
        ventana_ingreso,
        text="Nuevo Ingreso",
        font=ctk.CTkFont(size=22, weight="bold"), 
        text_color="green"       
    ).pack(pady=(30, 20))

    ctk.CTkLabel(
        ventana_ingreso,
        text="Fecha",
        font=ctk.CTkFont(size=13),
        text_color="gray"
    ).pack(anchor="w", padx=50)

    campo_fecha = ctk.CTkEntry(
        ventana_ingreso,
        width=320,
        height=40,
        placeholder_text="DD/MM/AAAA"
    )
    campo_fecha.pack(pady=(0, 12))
    campo_fecha.insert(0, date.today().strftime("%d/%m/%Y"))

    ctk.CTkLabel(
         ventana_ingreso,
         text="Monto ($)",
         font=ctk.CTkFont(size=13),
         text_color="gray"
    ).pack(anchor="w", padx=50)

    campo_monto = ctk.CTkEntry(
        ventana_ingreso, 
        width=320,
        height=40,
        placeholder_text="Ejemplo: 1500000"
    )
    campo_monto.pack(pady=(0, 12))

    ctk.CTkLabel(
        ventana_ingreso,
        text="Categoria",
        font=ctk.CTkFont(size=13),
        text_color="gray"
    ).pack(anchor="w", padx=50)

    campo_categoria = ctk.CTkOptionMenu(
        ventana_ingreso,
        width=320,
        height=40,
        values=["Salario", "Freelance", "Negocio", "entas", "Otros"]
    )
    campo_categoria.pack(pady=(0, 12))

    ctk.CTkLabel(
        ventana_ingreso,
        text="Descripción (opcional)",
        font=ctk.CTkFont(size=13),
        text_color="gray"
    ).pack(anchor="w", padx=50)

    campo_descripcion = ctk.CTkEntry(
        ventana_ingreso,
        width=320,
        height=40,
        placeholder_text="Ejemplo: Salario mes de mayo"
    )
    campo_descripcion.pack(pady=(0, 20))

    def guardar():

        monto_texto = campo_monto.get()
        fecha = campo_fecha.get()
        categoria = campo_categoria.get()
        descripcion = campo_descripcion.get()

        if monto_texto =="":
            messagebox.showerror("Error", "El monto no puede estar vacio")
            return
        try:
            monto = float(monto_texto)
        except ValueError:
            messagebox.showerror("Error", "El monto debe ser un numero. Ejemplo: 1500000")
            return
        
        if monto <= 0:
            messagebox.showerror("Error", "El monto debe ser mayor a cero.")
            return
        
        ingreso = {
            "fecha": fecha,
            "monto": monto,
            "categoria": categoria,
            "descripcion": descripcion
        }
        ingresos.append(ingreso)

        messagebox.showinfo("Guardado", f"Ingreso de ${monto:,.0f} registrado correctamente")
        ventana_ingreso.destroy()

    ctk.CTkButton(
        ventana_ingreso,
        text="Guardar Ingreso",
        width=320,
        height=50,
        font=ctk.CTkFont(size=15, weight="bold"),
        fg_color="#1D9E75",
        hover_color="#0F6E56",
        command=guardar
    ).pack()                                         
    
def registrar_gasto():
    ventana_gasto = ctk.CTkToplevel()
    ventana_gasto.title("Registrar Gasto")
    ventana_gasto.geometry("420x520")
    ventana_gasto.resizable(False, False)
    ventana_gasto.grab_set()

    ctk.CTkLabel(
        ventana_gasto,
        text="Nuevo Gasto",
        font=ctk.CTkFont(size=22, weight="bold"),
        text_color="red"
    ).pack(pady=(30, 20))

    ctk.CTkLabel(
        ventana_gasto,
        text="Fecha",
        font=ctk.CTkFont(size=13),
        text_color="gray"
    ).pack(anchor="w", padx=50)

    campo_fecha = ctk.CTkEntry(
        ventana_gasto,
        width=320,
        height=40,
        placeholder_text="DD/MM/AAAA"
    )
    campo_fecha.pack(pady=(0, 12))
    campo_fecha.insert(0, date.today().strftime("%d/%m/%Y"))
    
    ctk.CTkLabel(
        ventana_gasto,
        text="Monto ($)",
        font=ctk.CTkFont(size=13),
        text_color="gray"
    ).pack(anchor="w", padx=50)

    campo_monto = ctk.CTkEntry(
        ventana_gasto,
        width=320,
        height=40,
        placeholder_text="Ejemplo: 1500000"
    )
    campo_monto.pack(pady=(0, 12))

    ctk.CTkLabel(
        ventana_gasto,
        text="Categoria",
        font=ctk.CTkFont(size=13),
        text_color="gray"
    ).pack(anchor="w", padx=50)

    campo_categoria = ctk.CTkOptionMenu(
        ventana_gasto,
        width=320,
        height=40,
        values=["Alimentación", "Transporte", "Vivienda", "Entretenimiento",
                "Suscripciones", "Otros"]
    )
    campo_categoria.pack(pady=(0, 12))

    ctk.CTkLabel(
        ventana_gasto,
        text="Descripción (opcional)",
        font=ctk.CTkFont(size=13),
        text_color="gray"
    ).pack(anchor="w", padx=50)

    campo_descripcion = ctk.CTkEntry(
        ventana_gasto,
        width=320,
        height=40,
        placeholder_text="Ejemplo: Pago de Netflix"
    )
    campo_descripcion.pack(pady=(0, 20))

    def guardar():

        monto_texto = campo_monto.get()
        fecha = campo_fecha.get()
        categoria = campo_categoria.get()
        descripcion= campo_descripcion.get()

        if monto_texto == "":
            messagebox.showerror("Error", "El monto debe ser un numero. Ejemplo: 1500000")
            return
        try: 
            monto = float(monto_texto)
        except ValueError:
            messagebox.showerror("Error", "El monto debe ser un numero. Ejemplo: 1500000")
            return
        if monto <= 0:
            messagebox.showerror("Error", "El monto debe ser mayor a cero.")
            return
        
        gasto = {
            "fecha": fecha,
            "monto": monto, 
            "categoria": categoria,
            "descripcion": descripcion
        }
        gastos.append(gasto)
        messagebox.showinfo("Guardado", f"Gasto de ${monto:,.0f} registrado correctamente")
        ventana_gasto.destroy()

    ctk.CTkButton(
        ventana_gasto,
        text="Guardar Gasto",
        width=320,
        height=50,
        font=ctk.CTkFont(size=15, weight="bold"),
        fg_color="#CF0C0C",
        hover_color="#C50707",
        command=guardar
    ).pack()
    
def ver_resumen():
    ventana_resumen = ctk.CTkToplevel()
    ventana_resumen.title("Resumen financiero")
    ventana_resumen.geometry("400x400")
    ventana_resumen.resizable(True, True)
    ventana_resumen.grab_set()

    ctk.CTkLabel(
        ventana_resumen,
        text="Resumen Financiero",
        font=ctk.CTkFont(size=22, weight="bold")
    ).pack(pady=(30 , 20))

    ctk.CTkLabel(
        ventana_resumen,
        text="Ingresos",
        font=ctk.CTkFont(size=18),
        text_color="green"
    ).pack(anchor="w", padx=50)

    total_ingreso = 0
    total_gasto = 0
    

    for ingreso in ingresos:

        if ingreso["descripcion"]:
            text=f"{ingreso['categoria']}, {ingreso['descripcion']}."
        else: 
            text=f"{ingreso['categoria']}."

        ctk.CTkLabel(
            ventana_resumen,
            text=f"{ingreso['fecha']}: ${ingreso['monto']:,.0f}, {text}",
            font=ctk.CTkFont(size=14),
            text_color="gray"
        ).pack(anchor="w", padx=50)
        total_ingreso = total_ingreso + ingreso["monto"]

    ctk.CTkLabel(
        ventana_resumen,
        text=f"Total ingresos ${total_ingreso:,.0f}",
        font=ctk.CTkFont(size=14),
        text_color="gray"        
    ).pack(anchor="w", padx=50)   
   
    ctk.CTkLabel(
        ventana_resumen,
        text="Gastos",
        font=ctk.CTkFont(size=18),
        text_color="red"
    ).pack(anchor="w", padx=50)   

    
    for gasto in gastos:
        
        if gasto["descripcion"]:
           text=f"{gasto['categoria']}, {gasto['descripcion']}."
        else:
            text=f"{gasto['categoria']}."

        ctk.CTkLabel(
            ventana_resumen, 
            text=f"{gasto['fecha']}: ${gasto['monto']:,.0f}, {text}",
            font=ctk.CTkFont(size=14),
            text_color="gray"
        ).pack(anchor="w", padx=50)  
        total_gasto = total_gasto + gasto["monto"]

    ctk.CTkLabel(
        ventana_resumen,
        text=f"Total gastos ${total_gasto:,.0f}",
        font=ctk.CTkFont(size=14),
        text_color="gray"
    ).pack(anchor="w", padx=50)

    if total_ingreso - total_gasto < 0:
        color = "red"
    else:
        color = "blue"
    ctk.CTkLabel(
        ventana_resumen,
        text_color=color,
        text = f"Balance: ${total_ingreso - total_gasto:,.0f}",
        font = ctk.CTkFont(size=14),
    ).pack(anchor="w", padx=50)

def crear_ventana():

    ctk.set_appearance_mode("dark")
    ctk.set_default_color_theme("blue")

    ventana = ctk.CTk()
    ventana.title("Calculadora de Gastos del Hogar")
    ventana.geometry("480x520")
    ventana.resizable(False, False)

    ctk.CTkLabel(
        ventana,
        text="Calculadora de Gastos",
        font=ctk.CTkFont(size=26, weight="bold")
    ).pack(pady=(50, 0))

    ctk.CTkLabel(
        ventana,
        text="Controla tus finanzas personales",
        font=ctk.CTkFont(size=16),
        text_color="gray"
    ).pack(pady=(0, 40))

    ctk.CTkButton(
        ventana,
        text="Registrar Ingreso",
        width=320,
        height=55,
        font=ctk.CTkFont(size=15, weight="bold"),
        fg_color="#1D9E75",
        hover_color="#0F6E56",
        command=registrar_ingreso
    ).pack(pady=10)

    ctk.CTkButton(
        ventana,
        text="Registrar Gasto",
        width=320,
        height=55,
        font=ctk.CTkFont(size=15, weight="bold"),
        fg_color="#D85A30",
        hover_color="#993C1D",
        command=registrar_gasto
    ).pack(pady=10)

    ctk.CTkButton(
        ventana,
        text="Ver Resumen",
        width=320,
        height=55,
        font=ctk.CTkFont(size=15, weight="bold"),
        command=ver_resumen
    ).pack(pady=10)

    ventana.mainloop()


if __name__ == "__main__":
    crear_ventana()
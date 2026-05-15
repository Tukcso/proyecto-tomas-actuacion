import tkinter as tk
from tkinter import filedialog, messagebox
import json
import os
import shutil
import time
import random
from PIL import Image, ImageTk

# Configuración
ARCHIVO_JSON = 'datos_objetivos.json'
CARPETA_IMAGENES = 'imagenes'

if not os.path.exists(CARPETA_IMAGENES):
    os.makedirs(CARPETA_IMAGENES)

def cargar_datos():
    if not os.path.exists(ARCHIVO_JSON):
        with open(ARCHIVO_JSON, 'w', encoding='utf-8') as f:
            json.dump({}, f)
    try:
        with open(ARCHIVO_JSON, 'r', encoding='utf-8') as f:
            contenido = f.read().strip()
            return json.loads(contenido) if contenido else {}
    except:
        return {}

def guardar_datos(datos):
    with open(ARCHIVO_JSON, 'w', encoding='utf-8') as f:
        json.dump(datos, f, indent=4, ensure_ascii=False)

def cargar_y_redimensionar_imagen(ruta_relativa, ancho_max=400, alto_max=400):
    ruta_completa = os.path.join(CARPETA_IMAGENES, ruta_relativa)
    try:
        if os.path.exists(ruta_completa):
            img_pil = Image.open(ruta_completa)
            img_pil.thumbnail((ancho_max, alto_max), Image.Resampling.LANCZOS)
            return ImageTk.PhotoImage(img_pil)
    except:
        pass
    return None

def buscar_objetivo(event=None):
    global foto_actual
    busqueda = entrada_busqueda.get().lower().strip()
    if not busqueda: return

    caja_resultados.delete(1.0, tk.END)
    lbl_foto.config(image='', text="ESPERANDO\nCONEXIÓN...")
    ventana.update()

    # 1. Simulación de Filtrado en Consola (Efecto Hacker)
    lineas_simulacion = [
        f"> ESTABLECIENDO CONEXIÓN CON global_db...",
        f"> QUERY: SELECT * FROM global_nodes WHERE data ILIKE '%{busqueda}%'",
        f"> MATCHES GLOBALES ENCONTRADOS: {random.randint(12000, 54000):,}",
        "> APLICANDO FILTRO DE PROXIMIDAD GEOGRÁFICA (CABA)...",
        "> INTERCEPTANDO METADATOS Y DESCARTANDO FALSOS POSITIVOS...",
        "> MATCH ÚNICO AISLADO. DESENCRIPTANDO PERFIL..."
    ]

    for linea in lineas_simulacion:
        caja_resultados.insert(tk.END, linea + "\n")
        ventana.update() # Fuerza a la interfaz a mostrar la línea
        time.sleep(0.8)  # Pausa de casi un segundo por línea (puedes ajustarlo)

    caja_resultados.insert(tk.END, "\n" + "="*50 + "\n\n")
    ventana.update()

    # 2. Búsqueda Ambigua en la Base de Datos
    datos = cargar_datos()
    info_objetivo = None
    
    for alias, info in datos.items():
        # Busca coincidencia en Alias, Nombre, IP o Teléfono
        if (busqueda == alias.lower() or 
            busqueda == info.get('nombre_completo', '').lower() or
            busqueda == info.get('telefono', '').lower() or
            busqueda == info.get('ip', '').lower()):
            info_objetivo = info
            break

    # 3. Mostrar Resultados
    if info_objetivo:
        res = f"--- [REGISTRO DE INTELIGENCIA CLASIFICADO] ---\n"
        res += f"STATUS: LOCALIZADO\n"
        res += f"--------------------------------------------------\n"
        res += f"IDENTIDAD: {info_objetivo.get('nombre_completo', 'DESCONOCIDO')}\n"
        res += f"DIRECCION CONOCIDA: {info_objetivo.get('direccion', 'NO DISPONIBLE')}\n"
        res += f"TELÉFONO INTERCEPTADO: {info_objetivo.get('telefono', 'OCULTO')}\n"
        res += f"ÚLTIMA IP REGISTRADA: {info_objetivo.get('ip', 'ENMASCARADA')}\n"
        res += f"PERFIL: {info_objetivo.get('ocupacion', 'NO CLASIFICADO')}\n"
        res += f"--------------------------------------------------\n"
        res += f"VULNERABILIDADES IDENTIFICADAS:\n> {info_objetivo.get('vulnerabilidades', 'NINGUNA')}\n"
        
        caja_resultados.insert(tk.END, res)

        ruta_img = info_objetivo.get('imagen_ruta', '')
        if ruta_img:
            foto_actual = cargar_y_redimensionar_imagen(ruta_img)
            if foto_actual:
                lbl_foto.config(image=foto_actual, text="")
            else:
                lbl_foto.config(image='', text="ERROR DE RENDER\nFOTO CORRUPTA")
    else:
        caja_resultados.insert(tk.END, f"> ERROR 404: SUJETO NO ENCONTRADO EN LA RED.\n> LA CONEXIÓN SE HA CERRADO POR SEGURIDAD.")
        lbl_foto.config(image='', text="NO DATA")

def abrir_formulario_oculto(event=None):
    form = tk.Toplevel(ventana)
    form.title("Inyección de Datos de Red")
    form.geometry("450x700") # Un poco más alto para los nuevos campos
    form.configure(bg="#0a0a0a")
    
    ruta_imagen_seleccionada = tk.StringVar()

    def seleccionar_imagen():
        ruta = filedialog.askopenfilename(filetypes=[("Imágenes", "*.jpg *.png *.jpeg")])
        if ruta:
            nombre_archivo = os.path.basename(ruta)
            shutil.copy(ruta, os.path.join(CARPETA_IMAGENES, nombre_archivo))
            ruta_imagen_seleccionada.set(nombre_archivo)
            lbl_status_img.config(text=f"Imagen lista: {nombre_archivo}", fg="cyan")

    tk.Label(form, text="INYECCIÓN DE SUJETO", fg="red", bg="#0a0a0a", font=("Courier", 14, "bold")).pack(pady=10)

    def crear_campo(label):
        tk.Label(form, text=label, fg="#555555", bg="#0a0a0a").pack()
        e = tk.Entry(form, bg="#1a1a1a", fg="white", insertbackground="white")
        e.pack(pady=5, padx=20, fill="x")
        return e

    e_alias = crear_campo("Alias (Uso Interno):")
    e_nombre = crear_campo("Nombre Legal:")
    e_tel = crear_campo("Teléfono (Ej: +54911...):")
    e_ip = crear_campo("Dirección IP (Ej: 192.168.1.4):")
    e_dir = crear_campo("Dirección / Coordenadas:")
    e_ocu = crear_campo("Actividad / Ocupación:")
    e_vul = crear_campo("Vulnerabilidades:")

    tk.Button(form, text="SELECCIONAR FOTO DEL SUJETO", command=seleccionar_imagen, bg="#222", fg="white").pack(pady=10)
    lbl_status_img = tk.Label(form, text="No hay imagen", fg="gray", bg="#0a0a0a")
    lbl_status_img.pack()

    def guardar():
        alias = e_alias.get().lower().strip()
        if not alias: return
        datos = cargar_datos()
        datos[alias] = {
            "nombre_completo": e_nombre.get().strip(),
            "telefono": e_tel.get().strip(),
            "ip": e_ip.get().strip(),
            "direccion": e_dir.get().strip(),
            "ocupacion": e_ocu.get().strip(),
            "vulnerabilidades": e_vul.get().strip(),
            "imagen_ruta": ruta_imagen_seleccionada.get(),
            "estado": "RASTREO ACTIVO"
        }
        guardar_datos(datos)
        messagebox.showinfo("Éxito", "Sujeto inyectado en la base de datos global.")
        form.destroy()

    tk.Button(form, text="CONFIRMAR REGISTRO", bg="#440000", fg="white", command=guardar).pack(pady=15)

# --- Ventana Principal ---
ventana = tk.Tk()
ventana.title("OSINT - Base de Datos Global")
ventana.geometry("1000x700")
ventana.configure(bg="black")
ventana.bind('<Control-h>', abrir_formulario_oculto)

frame_superior = tk.Frame(ventana, bg="black")
frame_superior.pack(pady=20, fill="x")

tk.Label(frame_superior, text="SISTEMA DE LOCALIZACIÓN GLOBAL", fg="#00FF00", bg="black", font=("Courier", 16, "bold")).pack()
entrada_busqueda = tk.Entry(frame_superior, bg="#0a0a0a", fg="#00FF00", font=("Courier", 18), insertbackground="#00FF00", justify="center", borderwidth=1)
entrada_busqueda.pack(pady=10, padx=100, fill="x")
entrada_busqueda.bind('<Return>', buscar_objetivo)

frame_cuerpo = tk.Frame(ventana, bg="black")
frame_cuerpo.pack(expand=True, fill="both", padx=20, pady=10)

caja_resultados = tk.Text(frame_cuerpo, bg="#050505", fg="#00FF00", font=("Courier", 12), borderwidth=0)
caja_resultados.pack(side="left", expand=True, fill="both")

frame_foto = tk.Frame(frame_cuerpo, bg="#0a0a0a", width=400, height=400)
frame_foto.pack(side="right", padx=10)
frame_foto.pack_propagate(False)

lbl_foto = tk.Label(frame_foto, text="SIN SEÑAL", fg="#222", bg="#0a0a0a", font=("Courier", 20))
lbl_foto.pack(expand=True)

foto_actual = None
ventana.mainloop()
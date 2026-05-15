import tkinter as tk
import json
import os

def cargar_datos_json():
    ruta_archivo = "perfil_tomas.json"
    if os.path.exists(ruta_archivo):
        with open(ruta_archivo, "r", encoding="utf-8") as archivo:
            return json.load(archivo)
    else:
        return {
            "normal": "Error: No se encuentra el archivo 'perfil_tomas.json'.\nAsegurate de que esté en la misma carpeta.",
            "dark": "Error: Base de datos comprometida."
        }

class CVPersonaje:
    def __init__(self, root):
        self.root = root
        self.root.title("Dossier_Sujeto_T - Versión Presentación")
        self.root.geometry("850x650")
        
        # Color de fondo de la aplicación (Gris moderno, estilo app real)
        self.color_fondo_app = "#1e1e1e"
        self.root.configure(bg=self.color_fondo_app) 

        self.datos_cv = cargar_datos_json()

        # Usamos Text en lugar de Label para que parezca una planilla/documento real
        self.caja_texto = tk.Text(root, bg="#252526", fg="#e0e0e0", 
                                  font=("Helvetica", 12), wrap="word", 
                                  padx=40, pady=30, relief="flat",
                                  spacing1=5, spacing2=2, spacing3=5) # Da espaciado real a los párrafos
        
        # Empaquetamos la caja dejando un margen exterior para que parezca una hoja
        self.caja_texto.pack(expand=True, fill="both", padx=30, pady=30)

        # Cargar la vista normal por defecto
        self.mostrar_texto(self.datos_cv["normal"], "#e0e0e0")

        # Atajos de teclado
        self.root.bind("<Control-p>", self.mostrar_psicopata)
        self.root.bind("<Control-n>", self.mostrar_normal)

    def mostrar_texto(self, contenido, color_texto):
        self.caja_texto.config(state="normal") # Permitir edición temporal para cambiar el texto
        self.caja_texto.delete(1.0, tk.END)    # Limpiar todo lo anterior
        self.caja_texto.insert(tk.END, contenido)
        self.caja_texto.config(fg=color_texto)
        self.caja_texto.config(state="disabled") # Bloquear para que nadie lo pueda editar tipeando

    def mostrar_psicopata(self, event):
        # Cambia la paleta de colores a un modo oscuro/turbio
        self.mostrar_texto(self.datos_cv["dark"], "#ff6666") # Texto rojo suave
        self.root.title("ALERTA // DIRECTIVA OCULTA ACTIVA")
        self.root.configure(bg="#2d0a0a") # Fondo rojo muy oscuro para la ventana
        self.caja_texto.configure(bg="#1a0505") # Fondo rojo oscuro para la planilla

    def mostrar_normal(self, event):
        # Vuelve a la paleta de colores normal
        self.mostrar_texto(self.datos_cv["normal"], "#e0e0e0") # Texto gris clarito
        self.root.title("Dossier_Sujeto_T - Versión Presentación")
        self.root.configure(bg=self.color_fondo_app)
        self.caja_texto.configure(bg="#252526")

if __name__ == "__main__":
    root = tk.Tk()
    app = CVPersonaje(root)
    root.mainloop()
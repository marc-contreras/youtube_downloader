
#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
YouTube Downloader - Aplicación de escritorio para descargar videos de YouTube
Autor: Asistente AI
Fecha: 2025
"""

import tkinter as tk
from tkinter import ttk, filedialog, messagebox, scrolledtext
import os
import sys
import threading
import re
from pathlib import Path
import yt_dlp
from pydub import AudioSegment

class YouTubeDownloader:
    def __init__(self, root):
        self.root = root
        self.root.title("YouTube Downloader")
        self.root.geometry("600x500")
        self.root.resizable(True, True)
        
        # Variables
        self.download_path = tk.StringVar(value=str(Path.home() / "Downloads"))
        self.url_var = tk.StringVar()
        self.format_var = tk.StringVar(value="MP4")
        self.is_downloading = False
        
        self.setup_ui()
        
    def setup_ui(self):
        """Configurar la interfaz de usuario"""
        # Frame principal
        main_frame = ttk.Frame(self.root, padding="10")
        main_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        # Configurar el grid para que se expanda
        self.root.columnconfigure(0, weight=1)
        self.root.rowconfigure(0, weight=1)
        main_frame.columnconfigure(1, weight=1)
        
        # Título
        title_label = ttk.Label(main_frame, text="YouTube Downloader", 
                               font=("Arial", 16, "bold"))
        title_label.grid(row=0, column=0, columnspan=3, pady=(0, 20))
        
        # URL del video
        ttk.Label(main_frame, text="URL del video:").grid(row=1, column=0, sticky=tk.W, pady=5)
        url_entry = ttk.Entry(main_frame, textvariable=self.url_var, width=50)
        url_entry.grid(row=1, column=1, columnspan=2, sticky=(tk.W, tk.E), pady=5, padx=(10, 0))
        
        # Formato
        ttk.Label(main_frame, text="Formato:").grid(row=2, column=0, sticky=tk.W, pady=5)
        format_combo = ttk.Combobox(main_frame, textvariable=self.format_var, 
                                   values=["MP4", "MP3", "WAV"], state="readonly", width=15)
        format_combo.grid(row=2, column=1, sticky=tk.W, pady=5, padx=(10, 0))
        
        # Carpeta de destino
        ttk.Label(main_frame, text="Carpeta destino:").grid(row=3, column=0, sticky=tk.W, pady=5)
        
        path_frame = ttk.Frame(main_frame)
        path_frame.grid(row=3, column=1, columnspan=2, sticky=(tk.W, tk.E), pady=5, padx=(10, 0))
        path_frame.columnconfigure(0, weight=1)
        
        self.path_label = ttk.Label(path_frame, textvariable=self.download_path, 
                                   relief="sunken", padding="5")
        self.path_label.grid(row=0, column=0, sticky=(tk.W, tk.E), padx=(0, 5))
        
        browse_btn = ttk.Button(path_frame, text="Examinar", command=self.browse_folder)
        browse_btn.grid(row=0, column=1)
        
        # Botón de descarga
        self.download_btn = ttk.Button(main_frame, text="Descargar", 
                                      command=self.start_download, style="Accent.TButton")
        self.download_btn.grid(row=4, column=0, columnspan=3, pady=20)
        
        # Barra de progreso
        self.progress = ttk.Progressbar(main_frame, mode='indeterminate')
        self.progress.grid(row=5, column=0, columnspan=3, sticky=(tk.W, tk.E), pady=(0, 10))
        
        # Área de texto para mostrar el progreso
        ttk.Label(main_frame, text="Estado de la descarga:").grid(row=6, column=0, sticky=tk.W)
        
        self.log_text = scrolledtext.ScrolledText(main_frame, height=12, width=70)
        self.log_text.grid(row=7, column=0, columnspan=3, sticky=(tk.W, tk.E, tk.N, tk.S), pady=(5, 0))
        
        # Configurar expansión del área de texto
        main_frame.rowconfigure(7, weight=1)
        
        # Mensaje inicial
        self.log_message("¡Bienvenido al YouTube Downloader!")
        self.log_message("Pega la URL de YouTube, selecciona el formato y haz clic en Descargar.")
        
    def browse_folder(self):
        """Abrir diálogo para seleccionar carpeta de destino"""
        folder = filedialog.askdirectory(initialdir=self.download_path.get())
        if folder:
            self.download_path.set(folder)
            
    def log_message(self, message):
        """Agregar mensaje al área de texto"""
        self.log_text.insert(tk.END, f"{message}\n")
        self.log_text.see(tk.END)
        self.root.update_idletasks()
        
    def validate_youtube_url(self, url):
        """Validar si la URL es de YouTube"""
        youtube_patterns = [
            r'(https?://)?(www\.)?(youtube|youtu|youtube-nocookie)\.(com|be)/',
            r'(https?://)?(www\.)?youtu\.be/',
        ]
        
        for pattern in youtube_patterns:
            if re.search(pattern, url):
                return True
        return False
        
    def progress_hook(self, d):
        """Hook para mostrar el progreso de descarga"""
        if d['status'] == 'downloading':
            if 'total_bytes' in d:
                percent = d['downloaded_bytes'] / d['total_bytes'] * 100
                speed = d.get('speed', 0)
                speed_str = f"{speed/1024/1024:.1f} MB/s" if speed else "N/A"
                self.log_message(f"Descargando... {percent:.1f}% - Velocidad: {speed_str}")
            else:
                self.log_message("Descargando...")
                
        elif d['status'] == 'finished':
            self.log_message(f"Descarga completada: {os.path.basename(d['filename'])}")
            
    def download_video(self):
        """Función principal de descarga"""
        try:
            url = self.url_var.get().strip()
            format_choice = self.format_var.get()
            output_path = self.download_path.get()
            
            # Validaciones
            if not url:
                messagebox.showerror("Error", "Por favor ingresa una URL de YouTube")
                return
                
            if not self.validate_youtube_url(url):
                messagebox.showerror("Error", "La URL no parece ser de YouTube válida")
                return
                
            if not os.path.exists(output_path):
                messagebox.showerror("Error", "La carpeta de destino no existe")
                return
                
            self.log_message(f"Iniciando descarga en formato {format_choice}...")
            self.log_message(f"URL: {url}")
            self.log_message(f"Destino: {output_path}")
            
            # Configurar opciones de yt-dlp
            if format_choice == "MP4":
                ydl_opts = {
                    'format': 'best[ext=mp4]/best',
                    'outtmpl': os.path.join(output_path, '%(title)s.%(ext)s'),
                    'progress_hooks': [self.progress_hook],
                    'noplaylist': True,
                    'extract_flat': False,
                }
            else:  # MP3 o WAV
                desired_codec = 'mp3' if format_choice == "MP3" else 'wav'
                ydl_opts = {
                    'format': 'bestaudio/best',
                    'outtmpl': os.path.join(output_path, '%(title)s.%(ext)s'),
                    'progress_hooks': [self.progress_hook],
                    'noplaylist': True,
                    'prefer_ffmpeg': True,
                    'postprocessors': [{
                        'key': 'FFmpegExtractAudio',
                        'preferredcodec': desired_codec,
                        'preferredquality': '192',
                    }],
                }
            
            # Descargar con yt-dlp
            with yt_dlp.YoutubeDL(ydl_opts) as ydl:
                info = ydl.extract_info(url, download=True)
                title = info.get('title', 'video')
                
                # Si es MP3 o WAV, convertir el audio
                if format_choice in ["MP3", "WAV"]:
                    self.log_message("Convirtiendo audio...")
                    
                    # Buscar el archivo descargado
                    downloaded_files = []
                    for ext in ['.webm', '.m4a', '.mp3', '.wav', '.ogg']:
                        potential_file = os.path.join(output_path, f"{title}{ext}")
                        if os.path.exists(potential_file):
                            downloaded_files.append(potential_file)
                    
                    if downloaded_files:
                        input_file = downloaded_files[0]
                        output_ext = format_choice.lower()
                        output_file = os.path.join(output_path, f"{title}.{output_ext}")
                        
                        # Convertir usando pydub
                        audio = AudioSegment.from_file(input_file)
                        audio.export(output_file, format=output_ext)
                        
                        # Eliminar archivo temporal si es diferente
                        if input_file != output_file:
                            os.remove(input_file)
                            
                        self.log_message(f"Conversión completada: {os.path.basename(output_file)}")
                    else:
                        self.log_message("No se pudo encontrar el archivo descargado para conversión")
            
            self.log_message("¡Descarga completada exitosamente!")
            messagebox.showinfo("Éxito", "¡Video descargado exitosamente!")
            
        except Exception as e:
            error_msg = f"Error durante la descarga: {str(e)}"
            self.log_message(error_msg)
            messagebox.showerror("Error", error_msg)
        finally:
            self.is_downloading = False
            self.download_btn.config(text="Descargar", state="normal")
            self.progress.stop()
            
    def start_download(self):
        """Iniciar descarga en hilo separado"""
        if self.is_downloading:
            return
            
        self.is_downloading = True
        self.download_btn.config(text="Descargando...", state="disabled")
        self.progress.start()
        
        # Ejecutar descarga en hilo separado para no bloquear la UI
        download_thread = threading.Thread(target=self.download_video)
        download_thread.daemon = True
        download_thread.start()

def main():
    """Función principal"""
    root = tk.Tk()
    
    # Configurar estilo
    style = ttk.Style()
    if "clam" in style.theme_names():
        style.theme_use("clam")
    
    app = YouTubeDownloader(root)
    
    try:
        root.mainloop()
    except KeyboardInterrupt:
        print("\nAplicación cerrada por el usuario")
        sys.exit(0)

if __name__ == "__main__":
    main()


# YouTube Downloader

Una aplicación de escritorio simple para descargar videos de YouTube con interfaz gráfica desarrollada en Python usando tkinter.

## Características

- **Interfaz gráfica intuitiva** con tkinter
- **Descarga videos de YouTube** usando yt-dlp
- **Múltiples formatos**: MP4, MP3, WAV
- **Selector de carpeta de destino** personalizable
- **Progreso de descarga** en tiempo real
- **Validación de URLs** de YouTube
- **Manejo de errores** con mensajes informativos
- **Conversión de audio** automática para formatos MP3 y WAV

## Requisitos del Sistema

- Python 3.7 o superior
- Sistema operativo: Windows, macOS, o Linux
- Conexión a internet para descargar videos

## Instalación

### 1. Clonar o descargar el proyecto

```bash
# Si tienes git instalado
git clone <url-del-repositorio>
cd youtube_downloader

# O simplemente descarga los archivos y navega a la carpeta
```

### 2. Crear entorno virtual (recomendado)

```bash
# Crear entorno virtual
python3 -m venv .venv

# Activar entorno virtual
# En Linux/macOS:
source .venv/bin/activate

# En Windows:
.venv\Scripts\activate
```

### 3. Instalar dependencias

```bash
pip install -r requirements.txt
```

### Dependencias principales:
- **yt-dlp**: Para descargar videos de YouTube
- **pydub**: Para conversión de formatos de audio

## Uso

### 1. Ejecutar la aplicación

```bash
# Asegúrate de que el entorno virtual esté activado
source .venv/bin/activate  # Linux/macOS
# o
.venv\Scripts\activate     # Windows

# Ejecutar la aplicación
python main.py
```

### 2. Usar la interfaz

1. **Pegar URL**: Copia y pega la URL del video de YouTube en el campo correspondiente
2. **Seleccionar formato**: Elige entre MP4 (video), MP3 (audio) o WAV (audio)
3. **Elegir carpeta**: Haz clic en "Examinar" para seleccionar dónde guardar el archivo
4. **Descargar**: Haz clic en "Descargar" y espera a que termine el proceso

### 3. Formatos soportados

- **MP4**: Video completo con audio (calidad por defecto)
- **MP3**: Solo audio en formato MP3 comprimido
- **WAV**: Solo audio en formato WAV sin compresión

## Estructura del Proyecto

```
youtube_downloader/
├── main.py              # Aplicación principal
├── requirements.txt     # Dependencias de Python
├── README.md           # Este archivo
└── .venv/              # Entorno virtual (creado después de la instalación)
```

## Características Técnicas

### Interfaz de Usuario
- **tkinter**: Biblioteca estándar de Python para GUI
- **Diseño responsivo**: Se adapta al tamaño de la ventana
- **Área de progreso**: Muestra el estado de la descarga en tiempo real
- **Validación de entrada**: Verifica que las URLs sean de YouTube válidas

### Descarga y Conversión
- **yt-dlp**: Herramienta robusta para descargar videos de YouTube
- **pydub**: Conversión de audio entre diferentes formatos
- **Threading**: Descarga en segundo plano sin bloquear la interfaz
- **Manejo de errores**: Captura y muestra errores de manera amigable

## Solución de Problemas

### Error: "No module named 'yt_dlp'"
```bash
# Asegúrate de que el entorno virtual esté activado y reinstala
pip install --upgrade yt-dlp
```

### Error: "No module named 'pydub'"
```bash
# Instalar pydub
pip install pydub

# En algunos sistemas puede requerir ffmpeg
# Ubuntu/Debian:
sudo apt install ffmpeg

# macOS (con Homebrew):
brew install ffmpeg

# Windows: Descargar desde https://ffmpeg.org/
```

### La aplicación no inicia
```bash
# Verificar versión de Python
python --version

# Debe ser 3.7 o superior
# Si no, instalar una versión más reciente
```

### Error de descarga
- Verifica que la URL sea válida y el video esté disponible
- Algunos videos pueden tener restricciones geográficas
- Videos privados o eliminados no se pueden descargar

## Limitaciones

- Solo funciona con URLs de YouTube
- Requiere conexión a internet
- Algunos videos con restricciones no se pueden descargar
- La velocidad de descarga depende de tu conexión a internet

## Licencia

Este proyecto es de código abierto y está disponible bajo la licencia MIT.

## Contribuciones

Las contribuciones son bienvenidas. Por favor:

1. Fork el proyecto
2. Crea una rama para tu feature (`git checkout -b feature/AmazingFeature`)
3. Commit tus cambios (`git commit -m 'Add some AmazingFeature'`)
4. Push a la rama (`git push origin feature/AmazingFeature`)
5. Abre un Pull Request

## Soporte

Si encuentras algún problema o tienes sugerencias, por favor crea un issue en el repositorio del proyecto.

---

**Nota**: Este software es solo para uso educativo y personal. Respeta los términos de servicio de YouTube y los derechos de autor de los contenidos que descargues.

## seleccionar el entorno virtual de anaconda

conda activate ytdl
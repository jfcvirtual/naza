import yt_dlp
import os
import re

def gestionar_descarga_youtube(
    url: str, 
    idioma_subtitulo: str = 'es', 
    ruta_descarga: str = './descargas_youtube'
) -> None:
    """
    Descarga un video de YouTube y sus subtítulos en el idioma especificado.
    
    Parámetros:
    - url (str): La URL del video de YouTube.
    - idioma_subtitulo (str): Código del idioma para los subtítulos (ej. 'es' para español, 'en' para inglés).
    - ruta_descarga (str): Directorio donde se guardarán los archivos.
    """
    
    # 1. Crear el directorio de descarga si no existe
    os.makedirs(ruta_descarga, exist_ok=True)
    
    # 2. Configurar las opciones de yt-dlp
    ydl_opts = {
        # Plantilla de nombre de archivo: Título del video y extensión
        'outtmpl': os.path.join(ruta_descarga, '%(title)s.%(ext)s'),
        
        # Formato: Intenta obtener el mejor video mp4 y mejor audio m4a, o el mejor formato único disponible
        'format': 'bestvideo[ext=mp4]+bestaudio[ext=m4a]/best[ext=mp4]/best',
        
        # Configuración de subtítulos
        'writesubtitles': True,          # Descarga subtítulos subidos por el creador
        'writeautomaticsub': True,       # Utiliza subtítulos automáticos cuando no hay manuales para el mismo código
        'subtitleslangs': [rf'{re.escape(idioma_subtitulo)}(?:-(?-i:[A-Z]{{2}}|[0-9]{{3}}))?'],
        'subtitlesformat': 'srt',        # Formato de salida de los subtítulos (SRT es el más compatible)
        
        # Evitar la descarga de listas de reproducción completas si la URL apunta a una
        'noplaylist': True,
        
        # Silenciar la salida de consola de yt-dlp (opcional, cambiar a False para depuración)
        'quiet': False,
        'no_warnings': False,
    }

    try:
        print(f"Iniciando proceso de descarga para: {url}")
        
        # 3. Ejecutar la descarga dentro del contexto de YoutubeDL
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            # extract_info con download=True realiza la descarga
            info = ydl.extract_info(url, download=True)
            
            titulo_video = info.get('title', 'Video sin título')
            print(f"\n✅ Descarga completada exitosamente: '{titulo_video}'")
            
            # 4. Reportar los subtítulos seleccionados
            subtitulos_solicitados = info.get('requested_subtitles')
            if subtitulos_solicitados:
                idiomas_seleccionados = list(subtitulos_solicitados.keys())
                print(f"📝 Subtítulos seleccionados en los siguientes idiomas/códigos: {idiomas_seleccionados}")
            else:
                print(f"⚠️ No se encontraron subtítulos disponibles para el idioma '{idioma_subtitulo}'.")

    except yt_dlp.utils.DownloadError as e:
        print(f"❌ Error de descarga (posible restricción de edad, video privado o eliminado): {e}")
    except Exception as e:
        print(f"❌ Ocurrió un error inesperado: {e}")


if __name__ == "__main__":
    url = input("Introduce la URL del video de YouTube: ").strip()
    if not url:
        raise SystemExit("Error: debes introducir una URL.")

    gestionar_descarga_youtube(url, idioma_subtitulo='es')
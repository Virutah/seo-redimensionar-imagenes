import os
from PIL import Image

# Rutas
carpeta_origen = r"D:/"
carpeta_destino = r"D:/"

# Parámetros
ESCALA = 0.4       # 40% del tamaño original
CALIDAD = 75       # Compresión (70–80 es lo ideal para web)
EXTENSIONES = ('.webp',)

# Crear carpeta de destino si no existe
os.makedirs(carpeta_destino, exist_ok=True)

# Procesar imágenes
for archivo in os.listdir(carpeta_origen):
    if archivo.lower().endswith(EXTENSIONES):
        ruta_original = os.path.join(carpeta_origen, archivo)
        ruta_destino = os.path.join(carpeta_destino, archivo)

        try:
            with Image.open(ruta_original) as img:
                # Redimensionar manteniendo proporción
                nuevo_tamaño = (int(img.width * ESCALA), int(img.height * ESCALA))
                img = img.resize(nuevo_tamaño, Image.Resampling.LANCZOS)

                # Guardar redimensionada con compresión controlada
                img.save(ruta_destino, "WEBP", quality=CALIDAD, method=6)

            print(f"TODO OKAY {archivo} → reducido al {int(ESCALA*100)}% y comprimido ({CALIDAD}%)")

        except Exception as e:
            print(f"Error con {archivo}: {e}")

print("\nRedimensionado completado. Imágenes guardadas en:")
print(carpeta_destino)
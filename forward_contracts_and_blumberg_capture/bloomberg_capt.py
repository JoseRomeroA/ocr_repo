import os
import re
import pytesseract
import pandas as pd
from PIL import Image, ImageEnhance, ImageOps
from concurrent.futures import ThreadPoolExecutor

# === Configuración Tesseract ===
pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"

# === Carpetas ===
input_folder = "imagenes_bloomberg"   # carpeta donde tienes los PNG
output_folder = "resultado_bloomberg"
os.makedirs(output_folder, exist_ok=True)

# === Función para convertir TXT a Excel ===
def txt_a_excel(txt_path, excel_path):
    with open(txt_path, "r", encoding="utf-8") as f:
        contenido = f.read()

    datos = []

    # Expresión regular para capturar: Fecha (mm/dd/yyyy), Tasa (float), Descuento (float)
    pattern = re.compile(
        r"(\d{2}/\d{2}/\d{4})[,\s]*"      # Fecha
        r"(\d+\.\d+)\)?[,\s]*"             # Tasa (float) con posible paréntesis )
        r"(\d+\.\d+)"                       # Descuento (float)
    )

    matches = pattern.findall(contenido)
    for fecha, tasa, descuento in matches:
        datos.append([fecha, float(tasa), float(descuento)])

    df = pd.DataFrame(datos, columns=["Fecha", "Tasa_cero", "Descuento"])
    df.to_excel(excel_path, index=False)
    print(f"✅ Guardado en Excel: {excel_path}")

# === Función para preprocesar y extraer texto ===
def procesar_imagen(file_name):
    input_path = os.path.join(input_folder, file_name)
    output_name = os.path.splitext(file_name)[0]

    # Abrir imagen y preprocesar
    image = Image.open(input_path).convert("L")
    image = ImageOps.invert(image)
    enhancer = ImageEnhance.Contrast(image)
    image = enhancer.enhance(2)
    
    # Guardar imagen preprocesada
    preprocessed_path = os.path.join(output_folder, f"{output_name}_preprocesada.png")
    image.save(preprocessed_path)

    # Extraer texto en bruto
    config = "--psm 6"
    texto = pytesseract.image_to_string(image, config=config)

    # Guardar en TXT
    txt_path = os.path.join(output_folder, f"{output_name}.txt")
    with open(txt_path, "w", encoding="utf-8") as f:
        f.write(texto)

    # Convertir TXT a Excel
    excel_path = os.path.join(output_folder, f"{output_name}.xlsx")
    txt_a_excel(txt_path, excel_path)

    print(f"✅ Procesado {file_name}: TXT + Excel exportados")

# === Procesar en paralelo con 8 hilos ===
with ThreadPoolExecutor(max_workers=8) as executor:
    for file_name in os.listdir(input_folder):
        if file_name.lower().endswith(".png"):
            executor.submit(procesar_imagen, file_name)








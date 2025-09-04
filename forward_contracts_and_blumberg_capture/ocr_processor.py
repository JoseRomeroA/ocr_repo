import os
import json
import pytesseract
from PIL import Image, ImageEnhance
from concurrent.futures import ThreadPoolExecutor
from openai import AzureOpenAI
from collections import OrderedDict
from difflib import SequenceMatcher

from config import (
    PDF_FOLDER,
    OUTPUT_TXT_FOLDER,
    OUTPUT_FOLDER,
    ORDEN_CLAVES,
    OPENAI_API_KEY,
    OPENAI_ENDPOINT,
    OPENAI_API_VERSION,
    OPENAI_MODEL,
    TESSERACT_PATH,
)
from tools import pdf_to_images


# === Configuración Tesseract ===
pytesseract.pytesseract.tesseract_cmd = TESSERACT_PATH

# === Cliente Azure OpenAI ===
openai_client = AzureOpenAI(
    api_key=OPENAI_API_KEY,
    azure_endpoint=OPENAI_ENDPOINT,
    api_version=OPENAI_API_VERSION,
)


# === Función de similitud ===
def similar(a, b):
    """
    Calcula la similitud entre dos cadenas de texto usando el algoritmo de
    SequenceMatcher.

    Args:
        a (str): La primera cadena de texto.
        b (str): La segunda cadena de texto.

    Returns:
        float: Un valor entre 0.0 y 1.0 que representa el porcentaje de similitud.
    """
    return SequenceMatcher(None, a.lower(), b.lower()).ratio()


# === Buscar sección de Condiciones Financieras usando porcentaje de coincidencia ===
def buscar_condiciones_por_similitud(text, umbral=0.8, max_lineas=40):
    """
    Busca la sección de 'Condiciones Financieras' en un texto de documento
    utilizando una comparación de similitud.

    Itera sobre cada línea del texto para encontrar una que coincida con
    "condiciones financieras" por encima de un umbral de similitud. Si la
    encuentra, devuelve las siguientes 'max_lineas' para su procesamiento.

    Args:
        text (str): El texto completo de una página del documento.
        umbral (float, opcional): El porcentaje mínimo de similitud para
                                   considerar una coincidencia. Por defecto es 0.8.
        max_lineas (int, opcional): El número máximo de líneas a extraer
                                     después de encontrar la coincidencia. Por
                                     defecto es 40.

    Returns:
        str: El texto de la sección de condiciones financieras si se encuentra,
             o None en caso contrario.
    """
    lineas = text.splitlines()
    for i, linea in enumerate(lineas):
        if similar(linea.strip(), "condiciones financieras") >= umbral:
            return "\n".join(lineas[i : i + max_lineas])
    return None


# === OCR por página con limpieza extra ===
def ocr_page(index_page_tuple):
    """
    Realiza el reconocimiento óptico de caracteres (OCR) en una sola página de imagen.

    Aplica una serie de preprocesamientos a la imagen para mejorar la calidad del
    texto antes del OCR:
    1. Convierte la imagen a escala de grises.
    2. Aumenta el contraste.
    3. Binariza la imagen para hacer el texto blanco o negro puro.
    Finalmente, utiliza `pytesseract` para extraer el texto y lo limpia de caracteres
    de formato no deseados.

    Args:
        index_page_tuple (tuple): Una tupla que contiene el índice de la página
                                  y el objeto de imagen de la página.

    Returns:
        tuple: Una tupla con el índice de la página y el texto extraído.
    """
    i, page = index_page_tuple
    gray = page.convert("L")
    gray = ImageEnhance.Contrast(gray).enhance(2)
    gray = gray.point(lambda x: 0 if x < 140 else 255, "1")
    text = pytesseract.image_to_string(gray, lang="spa", config="--oem 1 --psm 6")
    text = text.replace("\x0c", "").replace("\u200b", "").strip()
    return i, text


# === Función segura para extraer JSON del LLM ===
def extraer_json_seguro(response_content):
    """
    Intenta parsear una cadena de texto como un objeto JSON de forma segura.

    Si el parsing falla (por un formato JSON inválido), devuelve un diccionario
    vacío en lugar de lanzar una excepción, evitando que el programa se detenga.

    Args:
        response_content (str): La cadena de texto que se espera que sea un JSON.

    Returns:
        dict: El diccionario JSON si el parsing es exitoso, o un diccionario
              vacío en caso de error.
    """
    try:
        return json.loads(response_content)
    except Exception:
        return {}


# === Procesamiento de un PDF ===
def procesar_pdf(file_name):
    """
    Función principal para procesar un único archivo PDF.

    Orquesta el flujo de trabajo completo para un documento individual:
    1. Convierte el PDF en una lista de imágenes de páginas.
    2. Realiza OCR en cada página de manera paralela para acelerar el proceso.
    3. Guarda el texto extraído de todo el documento en un archivo .txt.
    4. Busca la sección de "Condiciones Financieras" en el texto de cada página.
    5. Si la encuentra, usa un modelo de lenguaje de Azure OpenAI para extraer
       los datos clave y ordenarlos según una configuración predefinida.
    6. Si la sección no se encuentra, genera un resultado vacío con solo el
       nombre del archivo.

    Args:
        file_name (str): El nombre del archivo PDF a procesar.

    Returns:
        list: Una lista de diccionarios (OrderedDict) con los datos extraídos
              de los contratos encontrados.
    """
    resultados_totales = []

    pdf_path = os.path.join(PDF_FOLDER, file_name)
    txt_name = os.path.splitext(file_name)[0] + ".txt"
    output_txt = os.path.join(OUTPUT_TXT_FOLDER, txt_name)

    print(f"\n📄 Procesando: {file_name}")

    # Convertir PDF a imágenes
    try:
        pages = pdf_to_images(pdf_path)
    except Exception as e:
        print(f"❌ Error al convertir {file_name}: {e}")
        return []

    # OCR paralelo
    with ThreadPoolExecutor(max_workers=os.cpu_count()) as executor:
        results = list(executor.map(ocr_page, enumerate(pages)))
    results.sort(key=lambda x: x[0])

    # Guardar TXT
    all_text = ""
    for i, text in results:
        all_text += f"\n--- Página {i + 1} ---\n{text}"
    with open(output_txt, "w", encoding="utf-8") as f:
        f.write(all_text)
    print(f"📝 TXT guardado en: {output_txt}")

    # Buscar sección de condiciones financieras
    encontrado = False
    for i, text in results:
        texto_condiciones = buscar_condiciones_por_similitud(text)
        if texto_condiciones:
            encontrado = True
            print(f"📑 Sección detectada en página {i + 1}")

            prompt = f"""
Extrae los datos de este texto en JSON. Si algún dato no aparece, usa null.
Usa las claves en este orden: {ORDEN_CLAVES[2:]}
Agrega "pagina": {i + 1} y "archivo": "{file_name}" al inicio.

Texto:
{texto_condiciones}
"""
            try:
                response = openai_client.chat.completions.create(
                    model=OPENAI_MODEL,
                    messages=[
                        {
                            "role": "system",
                            "content": "Eres un asistente que extrae datos de contratos y devuelve JSON.",
                        },
                        {"role": "user", "content": prompt},
                    ],
                    temperature=0,
                )
                datos = extraer_json_seguro(response.choices[0].message.content)
            except Exception as e:
                print(f"⚠️ Error procesando {file_name} página {i + 1}: {e}")
                datos = {}

            datos_ordenados = OrderedDict()
            for key in ORDEN_CLAVES:
                datos_ordenados[key] = datos.get(key, None)
            resultados_totales.append(datos_ordenados)
            break

    if not encontrado:
        print("⚠️ No se encontró la sección de Condiciones Financieras en este archivo.")
        datos_ordenados = OrderedDict((key, None) for key in ORDEN_CLAVES)
        datos_ordenados["archivo"] = file_name
        resultados_totales.append(datos_ordenados)

    return resultados_totales


import os
import json
from collections import OrderedDict

from config import PDF_FOLDER, OUTPUT_FOLDER, ORDEN_CLAVES
from ocr_processor import procesar_pdf
from etl import generar_tabular 


def main():
    """
    Función principal que orquesta el flujo de trabajo para procesar documentos PDF.

    Este script actúa como el punto de entrada del programa. Su responsabilidad es:
    1. Recorrer todos los archivos PDF en la carpeta de entrada (`PDF_FOLDER`).
    2. Llamar al módulo `ocr_processor` para extraer datos de cada PDF.
    3. Consolidar los resultados de todos los documentos en una única estructura de datos.
    4. Guardar los resultados consolidados en un archivo JSON.
    5. Invocar al módulo `etl` para transformar los datos del JSON y generar un archivo Excel.
    """
    resultados_totales = []

    # Recorrer PDFs en la carpeta de entrada
    print(f"🔍 Buscando archivos PDF en la carpeta: {PDF_FOLDER}")
    for file_name in os.listdir(PDF_FOLDER):
        # Se asegura de procesar solo archivos que terminan en .pdf
        if not file_name.lower().endswith(".pdf"):
            continue

        print(f"\n--- Procesando archivo: {file_name} ---")
        # Llama a la función de procesamiento que maneja el OCR y el LLM.
        resultados = procesar_pdf(file_name)
        # Añade los resultados del archivo actual a la lista total.
        resultados_totales.extend(resultados)

    # Guardar JSON total
    if resultados_totales:
        # Define la ruta completa para el archivo JSON de salida.
        json_total_path = os.path.join(OUTPUT_FOLDER, "condiciones_totales.json")
        # Escribe los resultados consolidados en el archivo JSON.
        # 'ensure_ascii=False' permite guardar caracteres con acentos y tildes.
        # 'indent=2' formatea el JSON para una mejor legibilidad.
        with open(json_total_path, "w", encoding="utf-8") as f:
            json.dump(resultados_totales, f, ensure_ascii=False, indent=2)

        print(f"\n✅ JSON total guardado en: {json_total_path}")

        # === Llamar ETL para generar Excel ===
        # Pasa la ruta del archivo JSON recién creado a la función ETL para su
        # transformación y almacenamiento en formato tabular (Excel).
        generar_tabular(json_total_path, excel_name="contratos_totales.xlsx")

    else:
        print("\n⚠️ No se procesaron archivos o no se obtuvieron resultados.")


if __name__ == "__main__":
    # Esta es la estructura estándar para ejecutar el código cuando el script
    # se inicia directamente desde la línea de comandos.
    main()
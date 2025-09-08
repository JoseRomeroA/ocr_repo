import os

# Archivo de configuración para la aplicación de procesamiento de documentos.
# Este módulo centraliza todas las variables de entorno, rutas de carpetas y
# credenciales necesarias para el funcionamiento del programa.

# --- Configuración de Rutas y Carpetas ---

# Define la ruta de la carpeta donde se almacenan los archivos PDF de entrada.
# Se recomienda usar rutas relativas o absolutas completas para mayor portabilidad.
PDF_FOLDER = r"pruebas"

# Define la ruta de la carpeta principal donde se guardarán todos los resultados
# del procesamiento, como archivos de texto, datos tabulares, etc.
OUTPUT_FOLDER = r"resultado"
# Crea la carpeta de salida si no existe. `exist_ok=True` evita errores
# si la carpeta ya está presente, lo que es útil para ejecuciones repetidas.
os.makedirs(OUTPUT_FOLDER, exist_ok=True)

# Define la ruta para la subcarpeta específica donde se guardarán los textos
# extraídos de los contratos en formato .txt.
OUTPUT_TXT_FOLDER = r"textos_contratos_txt"
# Crea la subcarpeta para los archivos de texto.
os.makedirs(OUTPUT_TXT_FOLDER, exist_ok=True)

# Define la ruta de la carpeta donde se guardarán los datos extraídos en formato
# tabular (ej. archivos Excel o CSV).
# os.path.join(os.getcwd(), ...) construye una ruta absoluta, lo que garantiza
# que la carpeta se cree en el directorio de trabajo actual.
DATA_TABULAR_FOLDER = os.path.join(os.getcwd(), "data_tabular")
# Crea la carpeta para los datos tabulares.
os.makedirs(DATA_TABULAR_FOLDER, exist_ok=True)


# --- Configuración para Azure Blob Storage (Comentado) ---

# Conexión para el servicio de almacenamiento de Azure Blob.
# AZURE_STORAGE_CONNECTION_STRING = "DefaultEndpointsProtocol=...tu_connection_string..."

# Nombre del contenedor de entrada en Azure Blob, donde se suben los PDF.
# AZURE_CONTAINER_INPUT = "pdf-input"

# Nombre del contenedor de salida en Azure Blob, para guardar los resultados del OCR.
# AZURE_CONTAINER_OUTPUT = "ocr-output"


# --- Configuración de Motores OCR (Reconocimiento Óptico de Caracteres) ---

# Define el motor OCR a utilizar. Las opciones son:
# - "tesseract_local": Utiliza la instalación local de Tesseract.
# - "azure_doc_intelligence": Utiliza el servicio de Azure Document Intelligence.
OCR_ENGINE = "tesseract_local"

# Número de hilos para Tesseract. Un valor mayor puede acelerar el
# procesamiento, pero también consume más recursos.
TESSERACT_THREADS = 8

# Ruta completa al ejecutable de Tesseract en el sistema local.
# Es crucial que esta ruta sea correcta para que el OCR local funcione.
TESSERACT_PATH = r"C:\Program Files\Tesseract-OCR\tesseract.exe"

# Opciones para un hipotético servicio de Tesseract en la nube (no se usa
# en la configuración actual).
# TESSERACT_CLOUD_URL = "https://tu-tesseract-service.cloud/ocr"


# --- Configuración de Azure Document Intelligence (Comentado) ---

# Endpoint para el servicio de Azure Document Intelligence.
DOCUMENT_INTELLIGENCE_ENDPOINT = "https:"

# Clave de API para autenticarse con el servicio de Azure Document Intelligence.
DOCUMENT_INTELLIGENCE_KEY = ""


# --- Configuración de Modelos de Lenguaje (LLMs) ---

# Define el motor LLM a utilizar para el análisis del texto extraído.
# Opciones posibles: "gpt-4.1" o "DeepSeek-R1".
LLM_ENGINE = "gpt-4.1"

# Clave de API para autenticarse con el servicio de OpenAI.
OPENAI_API_KEY = ""

# URL del endpoint de la API de OpenAI.
OPENAI_ENDPOINT = "https:"

# Versión de la API de OpenAI a utilizar.
OPENAI_API_VERSION = "2024-12-01-preview"

# Nombre del modelo de OpenAI a invocar.
OPENAI_MODEL = "gpt-4.1"


# --- Configuración de DeepSeek-R1 (Comentado) ---

# Endpoint para el servicio de DeepSeek-R1.
# DEEPLLM_ENDPOINT = "https://rs-ai-foundry-eus2.services.ai.azure.com/models"

# Clave de API para autenticarse con el servicio de DeepSeek-R1.
# DEEPLLM_KEY = "4QTy39Va8AdxUdMYMBU0n5W4YnHgjoZmi9iWUYPdOjZ9tgyo6BCqJQQJ99BFACHYHv6XJ3w3AAAAACOG0swG"

# Nombre del modelo de DeepSeek-R1.
# DEEPLLM_MODEL = "DeepSeek-R1"


# --- Orden de las Claves de Extracción ---

# Define el orden específico en el que se esperan las claves (atributos)
# extraídas de los documentos. Esto es útil para estandarizar la salida
# de datos, como al escribir en un archivo Excel, asegurando que las columnas
# siempre estén en el mismo orden.
ORDEN_CLAVES = [
    "archivo",
    "pagina",
    "tipo_de_transaccion",
    "fecha_de_vencimiento",
    "vendedor",
    "comprador",
    "modalidad_de_cumplimiento",
    "moneda_extranjera",
    "monto_contratado",
    "tipo_de_cambio_de_contrato",
    "paridad_de_contrato",
    "precio_pactado",
    "tipo_de_cambio_de_referencia",
    "paridad_de_referencia",
    "bancos_de_referencia",
    "garantias",
    "forma_de_pago_moneda_nacional",
    "forma_de_pago_moneda_extranjera",
    "lugar_de_cumplimiento",
    "obligaciones_de_las_partes",
]
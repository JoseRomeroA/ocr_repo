import os

# Archivo de configuración para la aplicación de procesamiento de documentos.
# Este módulo centraliza todas las variables de entorno, rutas de carpetas y
# credenciales necesarias para el funcionamiento del programa.

# --- Configuración de Rutas y Carpetas ---

# Define la ruta de la carpeta donde se almacenan los archivos PDF de entrada.
PDF_FOLDER = r"pruebas"

# Define la ruta de la carpeta principal donde se guardarán todos los resultados
OUTPUT_FOLDER = r"resultado"
os.makedirs(OUTPUT_FOLDER, exist_ok=True)

OUTPUT_TXT_FOLDER = r"textos_contratos_txt"
os.makedirs(OUTPUT_TXT_FOLDER, exist_ok=True)

DATA_TABULAR_FOLDER = os.path.join(os.getcwd(), "data_tabular")
os.makedirs(DATA_TABULAR_FOLDER, exist_ok=True)

# --- Configuración de Motores OCR ---
OCR_ENGINE = "tesseract_local"
TESSERACT_THREADS = 8
TESSERACT_PATH = r"C:\Program Files\Tesseract-OCR\tesseract.exe"

# --- Configuración de Azure Document Intelligence ---
# ✅ CAMBIA ESTAS LÍNEAS - Usa variables de entorno
DOCUMENT_INTELLIGENCE_ENDPOINT = os.environ.get("AZURE_DOC_INTELLIGENCE_ENDPOINT")
DOCUMENT_INTELLIGENCE_KEY = os.environ.get("AZURE_DOC_INTELLIGENCE_KEY")

# --- Configuración de Modelos de Lenguaje (LLMs) ---
# ✅ CAMBIA ESTAS LÍNEAS - Usa variables de entorno
LLM_ENGINE = os.environ.get("LLM_ENGINE")
OPENAI_API_KEY = os.environ.get("OPENAI_API_KEY")
OPENAI_ENDPOINT = os.environ.get("OPENAI_ENDPOINT")
OPENAI_API_VERSION = os.environ.get("OPENAI_API_VERSION")
OPENAI_MODEL = os.environ.get("OPENAI_MODEL")

# --- Orden de las Claves de Extracción ---
ORDEN_CLAVES = [
    "archivo", "pagina", "tipo_de_transaccion", "fecha_de_vencimiento",
    "vendedor", "comprador", "modalidad_de_cumplimiento", "moneda_extranjera",
    "monto_contratado", "tipo_de_cambio_de_contrato", "paridad_de_contrato",
    "precio_pactado", "tipo_de_cambio_de_verificacion", "paridad_de_verificacion",
    "bancos_de_verificacion", "garantias", "forma_de_pago_moneda_nacional",
    "forma_de_pago_moneda_extranjera", "lugar_de_cumplimiento", "obligaciones_de_las_partes",
]

# --- Configuración eliminada por seguridad ---
# ❌ COMENTA O ELIMINA completamente estas secciones:
# Las siguientes configuraciones deben manejarse mediante variables de entorno
# para mayor seguridad.

# --- Configuración de DeepSeek-R1 (Eliminada por seguridad) ---
# DEEPLLM_ENDPOINT = os.environ.get("DEEPLLM_ENDPOINT")
# DEEPLLM_KEY = os.environ.get("DEEPLLM_KEY")
# DEEPLLM_MODEL = os.environ.get("DEEPLLM_MODEL")

# --- Configuración para Azure Blob Storage (Eliminada por seguridad) ---
# AZURE_STORAGE_CONNECTION_STRING = os.environ.get("AZURE_STORAGE_CONNECTION_STRING")
# AZURE_CONTAINER_INPUT = os.environ.get("AZURE_CONTAINER_INPUT")
# AZURE_CONTAINER_OUTPUT = os.environ.get("AZURE_CONTAINER_OUTPUT")
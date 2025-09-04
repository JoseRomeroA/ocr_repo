from pdf2image import convert_from_path
from config import TESSERACT_THREADS


def pdf_to_images(pdf_path):
    """
    Convierte un archivo PDF en una lista de objetos de imagen, uno por cada página.

    Utiliza la biblioteca `pdf2image` para realizar la conversión. Configura el
    proceso con una alta resolución (500 DPI) para mejorar la precisión del
    OCR, usa el formato PNG y aprovecha el procesamiento multiproceso para
    mayor velocidad.

    Args:
        pdf_path (str): La ruta completa al archivo PDF que se desea convertir.

    Returns:
        list: Una lista de objetos de imagen de PIL (Pillow), donde cada objeto
              representa una página del PDF.
    """
    return convert_from_path(
        pdf_path, dpi=500, fmt="png", thread_count=TESSERACT_THREADS
    )
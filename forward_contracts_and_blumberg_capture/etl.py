# etl.py
import json
import pandas as pd
import re
import os
from datetime import datetime
from config import DATA_TABULAR_FOLDER


def generar_tabular(json_path: str, excel_name: str = "contratos_totales.xlsx"):
    """
    Procesa un archivo JSON con datos de contratos y lo transforma en un archivo Excel
    limpio y estructurado.

    Esta función realiza el proceso de Extracción, Transformación y Carga (ETL):
    1. Lee un archivo JSON que contiene la información extraída de los contratos.
    2. Aplica una serie de funciones de limpieza y normalización a los datos.
       - Limpia valores numéricos como montos y tipos de cambio.
       - Normaliza cadenas de texto.
       - Unifica el formato de las fechas a DD/MM/YYYY.
    3. Convierte los datos limpios en un DataFrame de pandas.
    4. Guarda el DataFrame resultante en un archivo de Excel en la ruta especificada
       en la configuración global.

    Args:
        json_path (str): La ruta completa del archivo JSON de entrada.
        excel_name (str, opcional): El nombre del archivo de Excel de salida.
                                     Por defecto es "contratos_totales.xlsx".

    Returns:
        pd.DataFrame: El DataFrame de pandas creado, que contiene los datos limpios.
    """
    # Crear carpeta si no existe
    os.makedirs(DATA_TABULAR_FOLDER, exist_ok=True)

    # Cargar JSON
    with open(json_path, "r", encoding="utf-8") as f:
        data = json.load(f)

    # === Funciones de limpieza ===
    def limpiar_monto(valor):
        """
        Limpia un valor para convertirlo en un número flotante (float).

        Elimina caracteres no numéricos, puntos y comas para parsear el número
        correctamente. Ignora los casos con '.0' o ',0' al final.

        Args:
            valor: El valor a limpiar, puede ser de tipo str, int, etc.

        Returns:
            float: El monto limpio como un número flotante, o None si no es válido.
        """
        if not valor:
            return None
        valor_str = str(valor).strip()
        valor_str = re.sub(r"(\.0|,0|\.00|,00)$", "", valor_str)
        valor_str = re.sub(r"[^\d.,]", "", valor_str)
        valor_str = valor_str.replace(".", "").replace(",", "")
        try:
            return float(valor_str)
        except:
            return None

    def limpiar_tipo_cambio(valor):
        """
        Limpia un valor de tipo de cambio para dejar solo el número.

        Extrae la parte numérica de una cadena que puede contener texto
        adicional como "por USD".

        Args:
            valor: El valor de tipo de cambio a limpiar.

        Returns:
            float: El valor numérico del tipo de cambio, o None si no es válido.
        """
        if not valor:
            return None
        valor_str = str(valor).split("por")[0].strip()
        valor_str = re.sub(r"[^\d.,]", "", valor_str)
        try:
            return float(valor_str.replace(",", ""))
        except:
            return None

    def limpiar_string(valor):
        """
        Normaliza una cadena de texto eliminando comillas y espacios en blanco.

        Args:
            valor: La cadena de texto a limpiar.

        Returns:
            str: La cadena limpia, o el valor original si no es una cadena.
        """
        if isinstance(valor, str):
            return valor.replace('"', "").strip()
        return valor

    def limpiar_bancos(valor):
        """
        Limpia una cadena de texto de bancos eliminando corchetes.

        Args:
            valor: La cadena de texto a limpiar.

        Returns:
            str: La cadena limpia, o el valor original si no es una cadena.
        """
        if isinstance(valor, str):
            return valor.replace("[", "").replace("]", "").strip()
        return valor

    def limpiar_fecha(valor):
        """
        Unifica el formato de una fecha a DD/MM/YYYY.

        Intenta convertir la fecha de entrada, que puede tener diferentes
        formatos, a un formato estandarizado.

        Args:
            valor: La fecha a limpiar.

        Returns:
            str: La fecha formateada como DD/MM/YYYY, o None si no se puede parsear.
        """
        # Unifica fechas a formato DD/MM/YYYY
        if not valor:
            return None
        valor_str = str(valor).strip().replace("-", "/")
        try:
            fecha_dt = datetime.strptime(valor_str, "%d/%m/%Y")
            return fecha_dt.strftime("%d/%m/%Y")
        except:
            return None

    def limpiar_monto_por_dolar(valor):
        """
        Extrae y limpia un valor numérico que precede a la palabra 'por'.

        Útil para extraer montos de cadenas como "500 por USD". Normaliza
        los separadores de miles y decimales.

        Args:
            valor: La cadena a limpiar.

        Returns:
            str: El valor numérico limpio como cadena, o None si no es válido.
        """
        # Deja solo el valor antes de 'por USD' con coma como decimal
        if not valor:
            return None
        valor_str = str(valor).split("por")[0].strip()
        # Quitar caracteres no numéricos excepto , y .
        valor_str = re.sub(r"[^\d.,]", "", valor_str)
        # Ajustar separador decimal
        if "." in valor_str and "," in valor_str:
            valor_str = valor_str.replace(".", "")
        valor_str = valor_str.replace(".", ",")
        return valor_str

    # === Limpiar y normalizar datos ===
    # Itera sobre cada diccionario (fila) en los datos cargados.
    data_limpia = []
    for fila in data:
        # Aplica limpieza general a todas las cadenas de texto en la fila.
        fila_limpia = {k: limpiar_string(v) for k, v in fila.items()}
        
        # Aplica funciones de limpieza específicas a campos clave.
        fila_limpia["precio_pactado"] = limpiar_monto(fila_limpia.get("precio_pactado"))
        fila_limpia["monto_por_dolar"] = limpiar_monto_por_dolar(
            fila_limpia.get("tipo_de_cambio_de_contrato")
        )
        fila_limpia["fecha_de_vencimiento"] = limpiar_fecha(
            fila_limpia.get("fecha_de_vencimiento")
        )
        fila_limpia["bancos_de_referencia"] = limpiar_bancos(
            fila_limpia.get("bancos_de_referencia")
        )
        data_limpia.append(fila_limpia)

    # === Convertir a DataFrame ===
    # Convierte la lista de diccionarios limpios a un DataFrame de pandas.
    df = pd.DataFrame(data_limpia)

    # Guardar Excel
    # Construye la ruta de salida y guarda el DataFrame en un archivo .xlsx.
    excel_path = os.path.join(DATA_TABULAR_FOLDER, excel_name)
    df.to_excel(excel_path, index=False)
    print(f"\n✅ Datos tabulares guardados en: {excel_path}")

    return df
"""
Módulo para carga y preparación de datos CAPTCHA.

Este módulo proporciona funcionalidades para cargar imágenes CAPTCHA
y prepararlas para entrenamiento y evaluación.
"""
import numpy as np
from PIL import Image
from pathlib import Path
from typing import Tuple, List, Dict

from tensorflow.keras.utils import to_categorical
import tensorflow as tf

from config.project_config import PROJECT_CONFIG


class CaptchaDataLoader:
    """Cargador de datos para imágenes CAPTCHA."""
    
    def __init__(self, config=None):
        """
        Inicializar el cargador de datos.
        
        Args:
            config: Configuración del proyecto (opcional)
        """
        self.config = config or PROJECT_CONFIG
        self.valid_extensions = (".jpg", ".png", ".jpeg", ".bmp")
    
    def load_images_from_directory(self, directory: Path) -> Tuple[np.ndarray, np.ndarray]:
        """
        Cargar imágenes y etiquetas desde un directorio.
        
        Args:
            directory: Ruta al directorio con imágenes
            
        Returns:
            Tuple con arrays de imágenes y etiquetas
        """
        images, labels = [], []
        
        for file_path in directory.iterdir():
            if file_path.suffix.lower() in self.valid_extensions:
                try:
                    # Cargar y preprocesar imagen
                    image = self._load_and_preprocess_image(file_path)
                    images.append(image)
                    
                    # Extraer etiqueta
                    label = self._extract_label_from_filename(file_path)
                    labels.append(label)
                    
                except (IOError, ValueError) as e:
                    print(f"Error procesando archivo {file_path}: {e}")
        
        return np.array(images), np.array(labels)
    
    def _load_and_preprocess_image(self, file_path: Path) -> np.ndarray:
        """
        Cargar y preprocesar una imagen individual.
        
        Args:
            file_path: Ruta al archivo de imagen
            
        Returns:
            Array de imagen preprocesada
        """
        img = Image.open(file_path).convert("RGB")
        img = img.resize((self.config.IMG_WIDTH, self.config.IMG_HEIGHT))
        img_array = np.array(img, dtype=np.float32) / 255.0
        return img_array
    
    def _extract_label_from_filename(self, file_path: Path) -> List[int]:
        """
        Extraer etiqueta del nombre del archivo.
        
        Args:
            file_path: Ruta al archivo
            
        Returns:
            Lista de dígitos que forman la etiqueta
        """
        filename = file_path.stem
        # Extraer solo dígitos y tomar los últimos CAPTCHA_LENGTH caracteres
        digits = ''.join(filter(str.isdigit, filename))
        label = digits[-self.config.CAPTCHA_LENGTH:]
        
        if len(label) != self.config.CAPTCHA_LENGTH:
            raise ValueError(f"Etiqueta inválida en archivo {file_path}: {label}")
        
        return [int(digit) for digit in label]
    
    def convert_labels_to_categorical(self, labels: np.ndarray) -> List[np.ndarray]:
        """
        Convertir etiquetas a formato categórico.
        
        Args:
            labels: Array de etiquetas con forma (n_samples, CAPTCHA_LENGTH)
            
        Returns:
            Lista de arrays categóricos para cada posición del CAPTCHA
        """
        categorical_labels = []
        for i in range(self.config.CAPTCHA_LENGTH):
            categorical_labels.append(to_categorical(labels[:, i], self.config.NUM_CLASSES))
        return categorical_labels


def create_tf_dataset(images: np.ndarray, labels: List[np.ndarray], 
                      training: bool = True, config=None) -> tf.data.Dataset:
    """
    Crear dataset de TensorFlow con opción de aumento de datos.
    
    Args:
        images: Array de imágenes
        labels: Lista de etiquetas categóricas
        training: Si es True, aplica aumento de datos
        config: Configuración del proyecto
        
    Returns:
        Dataset de TensorFlow
    """
    config = config or PROJECT_CONFIG
    
    # Crear dataset
    dataset = tf.data.Dataset.from_tensor_slices((images, tuple(labels)))
    
    # Aplicar aumento de datos si es entrenamiento
    if training:
        from utils.data_augmentation import augment_data
        dataset = dataset.map(augment_data, num_parallel_calls=tf.data.AUTOTUNE)
    
    # Optimizar dataset
    dataset = dataset.shuffle(1000 if training else 1)
    dataset = dataset.batch(config.BATCH_SIZE)
    dataset = dataset.prefetch(tf.data.AUTOTUNE)
    
    return dataset
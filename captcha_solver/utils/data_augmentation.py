"""
Módulo de aumento de datos para CAPTCHAs.

Este módulo proporciona funciones para aumentar datos
y mejorar la generalización del modelo.
"""
import tensorflow as tf


def augment_data(image, *labels):
    """
    Función de aumento de datos para imágenes CAPTCHA.
    
    Args:
        image: Tensor de imagen
        *labels: Etiquetas asociadas
        
    Returns:
        Tupla con imagen aumentada y etiquetas
    """
    # Ajustar brillo aleatorio
    image = tf.image.random_brightness(image, 0.2)
    
    # Volteo horizontal aleatorio (puede no ser apropiado para todos los CAPTCHAs)
    # image = tf.image.random_flip_left_right(image)
    
    # Asegurar que los valores están en el rango [0, 1]
    image = tf.clip_by_value(image, 0.0, 1.0)
    
    return image, *labels
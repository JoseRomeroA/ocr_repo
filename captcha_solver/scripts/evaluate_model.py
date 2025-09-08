#!/usr/bin/env python3
"""
Script de evaluación para el modelo CAPTCHA.

Este script carga un modelo entrenado y evalúa su desempeño.
"""
import argparse
from pathlib import Path

import tensorflow as tf

from config.project_config import PROJECT_CONFIG
from data.data_loader import CaptchaDataLoader, create_tf_dataset
from utils.metrics import print_detailed_metrics


def main():
    """Función principal del script de evaluación."""
    # Configurar argumentos de línea de comandos
    parser = argparse.ArgumentParser(description='Evaluar modelo CAPTCHA')
    parser.add_argument('--model-path', type=str, required=True,
                        help='Ruta al modelo guardado')
    args = parser.parse_args()
    
    # Cargar modelo
    print(f"Cargando modelo desde {args.model_path}...")
    model = tf.keras.models.load_model(args.model_path)
    
    # Cargar datos de prueba
    print("Cargando datos de prueba...")
    data_loader = CaptchaDataLoader()
    X_test, y_test = data_loader.load_images_from_directory(PROJECT_CONFIG.TEST_DIR)
    y_test_cat = data_loader.convert_labels_to_categorical(y_test)
    
    # Crear dataset de prueba
    test_ds = create_tf_dataset(X_test, y_test_cat, training=False)
    
    # Evaluar modelo
    print("Evaluando modelo...")
    print_detailed_metrics(model, test_ds, PROJECT_CONFIG)


if __name__ == "__main__":
    main()
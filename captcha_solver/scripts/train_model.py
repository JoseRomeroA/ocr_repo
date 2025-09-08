#!/usr/bin/env python3
"""
Script de entrenamiento para el modelo CAPTCHA.

Este script carga los datos, entrena el modelo y guarda los resultados.
"""
import argparse
from pathlib import Path

from config.project_config import PROJECT_CONFIG
from data.data_loader import CaptchaDataLoader, create_tf_dataset
from models.model_builder import setup_mixed_precision, create_captcha_model
from utils.callbacks import get_training_callbacks
from utils.metrics import print_detailed_metrics


def main():
    """Función principal del script de entrenamiento."""
    # Configurar argumentos de línea de comandos
    parser = argparse.ArgumentParser(description='Entrenar modelo CAPTCHA')
    parser.add_argument('--epochs', type=int, default=PROJECT_CONFIG.EPOCHS,
                        help='Número de épocas de entrenamiento')
    parser.add_argument('--batch-size', type=int, default=PROJECT_CONFIG.BATCH_SIZE,
                        help='Tamaño del batch')
    args = parser.parse_args()
    
    # Actualizar configuración con argumentos
    PROJECT_CONFIG.EPOCHS = args.epochs
    PROJECT_CONFIG.BATCH_SIZE = args.batch_size
    
    # Configurar mixed precision
    setup_mixed_precision()
    
    # Cargar datos
    print("Cargando datos de entrenamiento...")
    data_loader = CaptchaDataLoader()
    X_train, y_train = data_loader.load_images_from_directory(PROJECT_CONFIG.TRAIN_DIR)
    y_train_cat = data_loader.convert_labels_to_categorical(y_train)
    
    print("Cargando datos de validación...")
    X_test, y_test = data_loader.load_images_from_directory(PROJECT_CONFIG.TEST_DIR)
    y_test_cat = data_loader.convert_labels_to_categorical(y_test)
    
    # Crear datasets
    print("Creando datasets...")
    train_ds = create_tf_dataset(X_train, y_train_cat, training=True)
    val_ds = create_tf_dataset(X_test, y_test_cat, training=False)
    
    # Crear modelo
    print("Creando modelo...")
    model = create_captcha_model()
    
    # Mostrar resumen del modelo
    model.summary()
    
    # Obtener callbacks
    callbacks = get_training_callbacks()
    
    # Entrenar modelo
    print("Iniciando entrenamiento...")
    history = model.fit(
        train_ds,
        validation_data=val_ds,
        epochs=PROJECT_CONFIG.EPOCHS,
        callbacks=callbacks,
        verbose=1
    )
    
    # Evaluar modelo
    print("\nEvaluando modelo...")
    print_detailed_metrics(model, val_ds, PROJECT_CONFIG)
    
    # Guardar modelo
    model.save("captcha_model.h5")
    print("Modelo guardado como 'captcha_model.h5'")


if __name__ == "__main__":
    main()
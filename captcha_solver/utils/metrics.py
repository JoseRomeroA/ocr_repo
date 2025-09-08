"""
Módulo de métricas personalizadas para evaluación de CAPTCHAs.

Este módulo proporciona métricas adicionales para evaluar
el desempeño del modelo en la tarea de reconocimiento de CAPTCHAs.
"""
import numpy as np
import tensorflow as tf


def calculate_full_captcha_accuracy(model: tf.keras.Model, dataset: tf.data.Dataset) -> float:
    """
    Calcular la exactitud de CAPTCHAs completos correctos.
    
    Args:
        model: Modelo entrenado
        dataset: Dataset de evaluación
        
    Returns:
        Porcentaje de CAPTCHAs completamente correctos
    """
    exact_matches = 0
    total_samples = 0
    
    for X_batch, y_batch in dataset:
        # Predecir batch
        y_pred_batch = model.predict(X_batch, verbose=0)
        
        # Convertir predicciones a clases
        y_pred_classes = np.stack([p.argmax(axis=1) for p in y_pred_batch], axis=1)
        
        # Convertir etiquetas verdaderas a clases
        y_true_classes = np.stack([y.numpy().argmax(axis=1) for y in y_batch], axis=1)
        
        # Contar coincidencias exactas
        exact_matches += np.sum(np.all(y_pred_classes == y_true_classes, axis=1))
        total_samples += X_batch.shape[0]
    
    return exact_matches / total_samples if total_samples > 0 else 0.0


def print_detailed_metrics(model: tf.keras.Model, dataset: tf.data.Dataset, config):
    """
    Imprimir métricas detalladas de evaluación.
    
    Args:
        model: Modelo entrenado
        dataset: Dataset de evaluación
        config: Configuración del proyecto
    """
    # Evaluar pérdida y precisión por dígito
    evaluation = model.evaluate(dataset, verbose=0)
    
    # Imprimir precisión por dígito
    if isinstance(evaluation, list):
        loss = evaluation[0]
        accuracies = evaluation[1:1+config.CAPTCHA_LENGTH]
        print(f"Pérdida total: {loss:.4f}")
        for i, acc in enumerate(accuracies):
            print(f"Precisión dígito {i}: {acc*100:.2f}%")
    else:
        print(f"Pérdida: {evaluation:.4f}")
    
    # Calcular y mostrar precisión de CAPTCHA completo
    full_accuracy = calculate_full_captcha_accuracy(model, dataset)
    print(f"Precisión CAPTCHA completo: {full_accuracy*100:.2f}%")
"""
Módulo de callbacks para entrenamiento.

Este módulo proporciona callbacks personalizados para el entrenamiento
del modelo CAPTCHA.
"""
from tensorflow.keras.callbacks import EarlyStopping, ReduceLROnPlateau

from config.project_config import PROJECT_CONFIG


def get_training_callbacks(config=None):
    """
    Obtener callbacks para el entrenamiento.
    
    Args:
        config: Configuración del proyecto
        
    Returns:
        Lista de callbacks de Keras
    """
    config = config or PROJECT_CONFIG
    
    early_stopping = EarlyStopping(
        monitor='val_loss',
        patience=config.PATIENCE_EARLY_STOP,
        restore_best_weights=True,
        verbose=1
    )
    
    reduce_lr = ReduceLROnPlateau(
        monitor='val_loss',
        factor=config.REDUCE_LR_FACTOR,
        patience=config.PATIENCE_REDUCE_LR,
        min_lr=config.MIN_LEARNING_RATE,
        verbose=1
    )
    
    return [early_stopping, reduce_lr]
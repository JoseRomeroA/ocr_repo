"""
Módulo para construcción de modelos CAPTCHA.

Este módulo proporciona funciones para crear y compilar modelos
de red neuronal para resolver CAPTCHAs.
"""
from tensorflow.keras import layers, models, mixed_precision
from tensorflow.keras.optimizers import Adam

from config.project_config import PROJECT_CONFIG


def setup_mixed_precision(config=None):
    """
    Configurar mixed precision para GPU si está habilitado.
    
    Args:
        config: Configuración del proyecto
    """
    config = config or PROJECT_CONFIG
    if config.USE_MIXED_PRECISION:
        mixed_precision.set_global_policy('mixed_float16')


def create_captcha_model(config=None) -> models.Model:
    """
    Crear modelo CNN para reconocimiento de CAPTCHA.
    
    Args:
        config: Configuración del proyecto
        
    Returns:
        Modelo de Keras compilado
    """
    config = config or PROJECT_CONFIG
    
    # Capa de entrada
    inputs = layers.Input(shape=(config.IMG_HEIGHT, config.IMG_WIDTH, 3))
    x = layers.BatchNormalization()(inputs)
    
    # Bloques convolucionales
    for filters in [32, 64, 128]:
        x = layers.Conv2D(filters, (3, 3), activation='relu', padding='same')(x)
        x = layers.Conv2D(filters, (3, 3), activation='relu', padding='same')(x)
        x = layers.MaxPooling2D((2, 2))(x)
        x = layers.Dropout(0.25)(x)
    
    # Capas fully connected
    x = layers.Flatten()(x)
    x = layers.Dense(512, activation='relu')(x)
    x = layers.BatchNormalization()(x)
    x = layers.Dropout(0.5)(x)
    
    # Múltiples salidas (una por cada dígito del CAPTCHA)
    outputs = []
    for i in range(config.CAPTCHA_LENGTH):
        output_name = f'digit_{i}'
        output = layers.Dense(config.NUM_CLASSES, activation='softmax', name=output_name)(x)
        outputs.append(output)
    
    # Crear y compilar modelo
    model = models.Model(inputs, outputs)
    model = compile_model(model, config)
    
    return model


def compile_model(model: models.Model, config=None) -> models.Model:
    """
    Compilar el modelo con optimizador, pérdida y métricas.
    
    Args:
        model: Modelo de Keras sin compilar
        config: Configuración del proyecto
        
    Returns:
        Modelo de Keras compilado
    """
    config = config or PROJECT_CONFIG
    
    # Configurar optimizador
    optimizer = Adam(learning_rate=config.LEARNING_RATE)
    
    # Configurar pérdida y métricas para cada dígito
    loss = {}
    metrics = {}
    for i in range(config.CAPTCHA_LENGTH):
        loss[f'digit_{i}'] = 'categorical_crossentropy'
        metrics[f'digit_{i}'] = 'accuracy'
    
    # Compilar modelo
    model.compile(
        optimizer=optimizer,
        loss=loss,
        metrics=metrics
    )
    
    return model
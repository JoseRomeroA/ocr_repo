"""
Configuración centralizada del proyecto CAPTCHA Solver.
"""
from dataclasses import dataclass
from pathlib import Path

@dataclass
class ProjectConfig:
    """Configuración principal del proyecto CAPTCHA Solver."""
    
    # Rutas de datos (relativas a la raíz del proyecto)
    TRAIN_DIR: Path = Path("data/train")    # ← Imágenes de entrenamiento
    TEST_DIR: Path = Path("data/test")      # ← Imágenes de prueba
    
    # Resto de la configuración permanece igual...
    IMG_HEIGHT: int = 60
    IMG_WIDTH: int = 150
    NUM_CLASSES: int = 10 # Dígitos del 0 al 9
    CAPTCHA_LENGTH: int = 4
    BATCH_SIZE: int = 64 #entrenada con una rtx 4070, de usar una gpu con menos memoria reducir a 32 0 16
    LEARNING_RATE: float = 1e-3
    MIN_LEARNING_RATE: float = 1e-5
    EPOCHS: int = 50
    PATIENCE_EARLY_STOP: int = 20
    PATIENCE_REDUCE_LR: int = 5
    REDUCE_LR_FACTOR: float = 0.2
    USE_MIXED_PRECISION: bool = True
    
    def __post_init__(self):
        """Validar configuraciones después de la inicialización."""
        self._validate_paths()
        self._validate_parameters()
    
    def _validate_paths(self):
        """Validar que las rutas existan."""
        # Nota: Estas validaciones ocurrirán al importar el módulo
        # Puedes comentarlas durante desarrollo si aún no has creado las carpetas
        if not self.TRAIN_DIR.exists():
            print(f"Advertencia: Directorio de entrenamiento no encontrado: {self.TRAIN_DIR}")
        if not self.TEST_DIR.exists():
            print(f"Advertencia: Directorio de prueba no encontrado: {self.TEST_DIR}")
    
    def _validate_parameters(self):
        """Validar parámetros del modelo."""
        if self.NUM_CLASSES <= 0:
            raise ValueError("NUM_CLASSES debe ser mayor que 0")
        if self.CAPTCHA_LENGTH <= 0:
            raise ValueError("CAPTCHA_LENGTH debe ser mayor que 0")
        if self.BATCH_SIZE <= 0:
            raise ValueError("BATCH_SIZE debe ser mayor que 0")

# Instancia global de configuración
PROJECT_CONFIG = ProjectConfig()
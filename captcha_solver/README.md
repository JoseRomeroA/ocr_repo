# CAPTCHA Solver

Sistema de reconocimiento de CAPTCHAs  del SII usando redes neuronales convolucionales con TensorFlow.

## 🚀 Características

- Reconocimiento de CAPTCHAS de 4 dígitos
- Arquitectura CNN optimizada para GPU
- Precisión mixta (mixed precision) para entrenamiento más rápido
- Aumento de datos para mejorar la generalización
- Pipeline completo de MLOps

## 📁 Estructura del proyecto├── config/ # Configuración del proyecto
├── data/ # Datos y carga de datos
│ ├── train/ # Imágenes de entrenamiento ← COLOCA TUS IMÁGENES AQUÍ
│ ├── test/ # Imágenes de prueba ← COLOCA TUS IMÁGENES AQUÍ
│ ├── init.py
│ └── data_loader.py # Módulo de carga de datos
├── models/ # Construcción y entrenamiento de modelos
├── utils/ # Utilidades (callbacks, métricas, etc.)
├── scripts/ # Scripts de entrenamiento y evaluación
├── tests/ # Tests unitarios
├── requirements.txt # Dependencias
├── setup.py # Configuración del paquete
└── README.md # Este archivo
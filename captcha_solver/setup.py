from setuptools import setup, find_packages

setup(
    name="captcha_solver",
    version="0.1.0",
    packages=find_packages(),
    install_requires=[
        "tensorflow>=2.8.0",
        "numpy>=1.21.0",
        "Pillow>=9.0.0",
    ],
    author="Tu Nombre",
    description="Sistema de reconocimiento de CAPTCHAs usando deep learning",
    python_requires=">=3.8",
)
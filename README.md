Discord Bot – Clasificación Nissan GTR

Este proyecto es un bot de Discord en Python que utiliza un modelo TensorFlow Lite para clasificar imágenes y determinar si un auto es un Nissan GTR R32 o R33.

🚀 Cómo funciona:
El usuario escribe !check y adjunta una imagen
El bot guarda la imagen temporalmente
La imagen se procesa con un modelo .tflite
El bot responde con la predicción

📁 Archivos principales:
bot.py → Inicializa el bot y define los comandos
utils.py → Procesa la imagen y ejecuta el modelo
model.tflite → Modelo de Machine Learning
labels.txt → Clases del modelo

🛠️ Tecnologías:
Python
discord.py
TensorFlow Lite
NumPy
Pillow

📌 Uso:
!check + imagen

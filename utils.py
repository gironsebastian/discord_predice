import numpy as np
from PIL import Image
import tensorflow as tf
import os


def get_class(model_path, labels_path, image_path):
    # ---- Validaciones ----
    if not os.path.exists(model_path):
        raise FileNotFoundError(f"No se encontró el modelo: {model_path}")

    if not os.path.exists(labels_path):
        raise FileNotFoundError(
            f"No se encontró el archivo de etiquetas: {labels_path}")

    if not os.path.exists(image_path):
        raise FileNotFoundError(f"No se encontró la imagen: {image_path}")

    # ---- Cargar modelo ----
    interpreter = tf.lite.Interpreter(model_path=model_path)
    interpreter.allocate_tensors()

    input_details = interpreter.get_input_details()
    output_details = interpreter.get_output_details()

    height = input_details[0]["shape"][1]
    width = input_details[0]["shape"][2]
    dtype = input_details[0]["dtype"]

    # ---- Cargar etiquetas ----
    with open(labels_path, "r", encoding="utf-8") as f:
        labels = [l.strip() for l in f.readlines() if l.strip()]

    # ---- Procesar imagen ----
    image = Image.open(image_path).convert("RGB")
    image = image.resize((width, height))
    img_array = np.array(image)

    if dtype == np.uint8:
        img_array = img_array.astype(np.uint8)
    else:
        img_array = img_array.astype(np.float32) / 255.0

    img_array = np.expand_dims(img_array, axis=0)

    # ---- Inferencia ----
    interpreter.set_tensor(input_details[0]["index"], img_array)
    interpreter.invoke()

    prediction = interpreter.get_tensor(output_details[0]["index"])

    # Asegurar forma correcta
    prediction = np.squeeze(prediction)

    index = int(np.argmax(prediction))

    if index >= len(labels):
        raise IndexError(
            f"El índice {index} no existe en labels.txt (tamaño {len(labels)})"
        )

    return labels[index]

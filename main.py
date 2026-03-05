# SafetyAI - Versión Gamificada con colores por tipo de usuario
# Clase Python Pro
# Niveles: 1 → Detectar, 2 → Guardar recortes, 3 → Dibujar cajas con colores

import os
import cv2
from imageai.Detection import ObjectDetection

CROPS_DIR = "road_users_crops"
os.makedirs(CROPS_DIR, exist_ok=True)

# Usuarios de la carretera y sus colores (BGR para OpenCV)
ROAD_USERS = {
    "person": (0, 0, 255),    # rojo
    "bicycle": (0, 255, 255), # amarillo
    "car": (255, 0, 0),       # azul
    "bus": (0, 165, 255),     # naranja
    "truck": (128, 0, 128),   # morado
    "train": (0, 255, 0)      # verde
}

# *FINALIZADO ---------- Nivel 0 ----------
def setup_detector(model_path="yolov3.pt"):
    detector = ObjectDetection()
    detector.setModelPath(model_path)
    detector.setModelTypeAsYOLOv3()
    detector.loadModel()
    return detector
    # Pista: setModelTypeAsYOLOv3() y setModelPath(model_path)
    # Pista: loadModel()
    

# *FINALIZADO ---------- Nivel 1 ----------
def detect_objects(detector, input_image):
    # Pista: detectObjectsFromImage con mínimo 30% probabilidad
    detections = detector.detectObjectsFromImage(
        input_image = input_image,
        output_image_path="output_temp.jpg",
        minimum_percentage_probability=30
    )

    return detections

# !INCOMPLETO ---------- Nivel 2 ----------
def save_crops(detections, input_image):
    img = cv2.imread(input_image)
    road_users_found = []

    for obj in detections:
        name = obj["name"]
        box = obj["box_points"]

        if name in ROAD_USERS:
            road_users_found.append(name)
            x1, y1, x2, y2 = box
            crop = img[y1:y2, x1:x2]
            filename = f"{name}_{x1}_{y1}.jpg"
            save_path = os.path.join(CROPS_DIR, filename)

            cv2.imwrite(save_path, crop)

            # Pista: recortar la imagen y guardar en CROPS_DIR
            pass

    print(f"Nivel 2 completado: recortes guardados en {CROPS_DIR}")
    return road_users_found

# !INCOMPLETO ---------- Nivel 3 ----------
def draw_boxes(detections, input_image, output_image):
    img = cv2.imread(input_image)

    for obj in detections:
        name = obj["name"]
        box = obj["box_points"]

        # Escoge color según tipo de usuario, si no está, usa verde por defecto
        color = ROAD_USERS.get(name, (0, 255, 0))
        x1, y1, x2, y2 = box
        cv2.rectangle(img, (x1, y1), (x2, y2), color, 2)
        cv2.putText(
            img,
            name,
            (x1, y1 - 10),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.7,
            color,
            2
        )
        # Pista: dibujar rectángulo con cv2.rectangle()
        # Pista: escribir nombre con cv2.putText()
        pass

    # Guardar imagen final
    cv2.imwrite(output_image, img)
    print(f"Nivel 3 completado: imagen con cajas guardada en {output_image}")

# ---------- Función principal ----------
def main():
    input_img = "input_image.jpg"
    output_img = "output_image_boxed.jpg"

    detector = setup_detector()
    detections = detect_objects(detector, input_img)

    # Nivel 2 → recortes
    road_users = save_crops(detections, input_img)

    # Nivel 3 → cajas con colores y etiquetas
    draw_boxes(detections, input_img, output_img)

    if road_users:
        print(f"SafetyAI: Usuarios de la carretera detectados: {road_users}")
    else:
        print("SafetyAI: No se detectaron usuarios de la carretera.")

if __name__ == "__main__":
    main()

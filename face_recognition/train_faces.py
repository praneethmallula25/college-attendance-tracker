import cv2
import os
import numpy as np

DATASET_PATH = "images/students"

faces = []
labels = []

print("Starting training...")

for student_id in os.listdir(DATASET_PATH):
    student_folder = os.path.join(DATASET_PATH, student_id)

    if not os.path.isdir(student_folder):
        continue

    for image_name in os.listdir(student_folder):
        image_path = os.path.join(student_folder, image_name)

        image = cv2.imread(image_path, cv2.IMREAD_GRAYSCALE)

        if image is None:
            continue

        image = cv2.resize(image, (200, 200))

        faces.append(image)
        labels.append(int(student_id))

print("Total faces collected:", len(faces))

model = cv2.face.LBPHFaceRecognizer_create()
model.train(faces, np.array(labels))
model.save("face_recognition/face_model.yml")

print("Training completed and model saved")


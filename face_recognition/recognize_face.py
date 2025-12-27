import cv2
import os
from datetime import date

# Import attendance function
import sys
sys.path.append(".")

from app import mark_attendance

# Load trained model
model = cv2.face.LBPHFaceRecognizer_create()
model.read("face_recognition/face_model.yml")

# Load Haar Cascade for face detection
face_cascade = cv2.CascadeClassifier(
    cv2.data.haarcascades + "haarcascade_frontalface_default.xml"
)

print("Starting camera... Press 'q' to quit")

cap = cv2.VideoCapture(0)

today = date.today().isoformat()
marked_students = set()

while True:
    ret, frame = cap.read()
    if not ret:
        break

    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

    faces = face_cascade.detectMultiScale(
        gray,
        scaleFactor=1.3,
        minNeighbors=5
    )

    for (x, y, w, h) in faces:
        face_img = gray[y:y+h, x:x+w]
        face_img = cv2.resize(face_img, (200, 200))

        student_id, confidence = model.predict(face_img)

        if confidence < 80 and student_id not in marked_students:
            mark_attendance(student_id, "Present")
            marked_students.add(student_id)

            label = f"ID {student_id} - Present"
        else:
            label = "Unknown"

        cv2.rectangle(frame, (x, y), (x+w, y+h), (0, 255, 0), 2)
        cv2.putText(
            frame,
            label,
            (x, y - 10),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.8,
            (0, 255, 0),
            2
        )

    cv2.imshow("Attendance System", frame)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()

# College Attendance Tracker with Face Recognition

## Overview

This project is an end-to-end college attendance tracking system that automatically marks student attendance using face recognition.  
It combines backend logic with computer vision to manage student records, prevent duplicate attendance, and generate attendance reports.

## Features

- Add and manage student records
- Mark daily attendance with validation
- Prevent duplicate attendance for the same day
- Generate attendance reports
- Face recognition using OpenCV (LBPH)
- Automatic attendance via webcam

## Tech Stack

- Python 3.11
- OpenCV (LBPH Face Recognizer)
- NumPy
- CSV-based data storage
- Git & GitHub

## Project Structure

college-attendance-tracker/
├── app.py                     # Backend attendance logic
├── data/
│   ├── students.csv            # Student master data
│   └── attendance.csv          # Attendance records
├── images/
│   └── students/               # Student face images (by ID)
├── face_recognition/
│   ├── train_faces.py          # Train LBPH face model
│   ├── recognize_face.py       # Live face recognition
│   └── face_model.yml          # Trained model
├── requirements.txt
└── README.md

## How the System Works

1. Student face images are collected and organized by student ID.
2. The LBPH face recognition model is trained using grayscale images.
3. The system opens the webcam and detects faces in real time.
4. Recognized faces are matched with stored student IDs.
5. Attendance is automatically marked in the backend.
6. Duplicate attendance for the same day is prevented.

## How to Run

1. Clone the repository
2. Create and activate a virtual environment
3. Install dependencies
4. Train the face recognition model
5. Run live face recognition

## What I Learned

- Designing backend systems with proper data validation
- Separating business logic from computer vision modules
- Face recognition using OpenCV LBPH
- Handling real-world errors and debugging Python environments
- Managing dependencies using virtual environments
- Writing clean, structured, and maintainable code

## Demo

- Run the face recognition module
- Look into `attendance.csv` for auto-marked attendance
- Press `q` to stop the webcam

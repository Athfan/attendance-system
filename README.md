# 🎯 AI Face Recognition Attendance System

An AI-powered attendance management system that uses **OpenCV** and **DeepFace** for real-time face recognition. The system automatically identifies registered users through a webcam and records their attendance in a SQLite database.

---

## 🚀 Features

- 📷 Real-time webcam-based face detection
- 🧠 Face verification using DeepFace (FaceNet model)
- 👤 Automatic attendance marking
- 🗃 SQLite database for attendance records
- 🐍 Python-based implementation
- 🐳 Dockerized application
- ☸️ Kubernetes deployment ready

---

## 🏗️ Project Architecture

```
                +-------------------+
                |     Webcam        |
                +---------+---------+
                          |
                          v
                 +------------------+
                 |     OpenCV       |
                 | Face Detection   |
                 +--------+---------+
                          |
                          v
                +-------------------+
                |    DeepFace       |
                | Face Verification |
                +--------+----------+
                         |
         +---------------+----------------+
         |                                |
         v                                v
   Known Person                     Unknown Person
         |                                |
         v                                |
+--------------------+                    |
| Attendance Module  |                    |
+---------+----------+                    |
          |                               |
          v                               |
+--------------------+                    |
| SQLite Database    |<-------------------+
+--------------------+
```

---

## 📂 Project Structure

```
attendance-system/
│
├── attendence_system/
│   ├── database/
│   ├── dataset/
│   ├── attendance.py
│   ├── camera.py
│   ├── face_detection.py
│   ├── face_encoding.py
│   ├── face_verify.py
│   ├── main.py
│   └── attendance.db
│
├── Dockerfile
├── requirements.txt
├── .dockerignore
├── .gitignore
├── new.py
└── README.md
```

---

## 🛠 Technologies Used

- Python 3.11+
- OpenCV
- DeepFace
- TensorFlow
- RetinaFace
- SQLite
- Docker
- Kubernetes
- Git & GitHub

---

## ⚙️ Installation

### Clone the Repository

```bash
git clone https://github.com/Athfan/attendance-system.git
cd attendance-system
```

### Create Virtual Environment

```bash
python -m venv .venv
```

### Activate

Windows

```bash
.venv\Scripts\activate
```

Linux / macOS

```bash
source .venv/bin/activate
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

---

## ▶️ Run the Project

```bash
python new.py
```

The webcam opens automatically and begins recognizing registered faces.

---

## 📁 Dataset Structure

```
dataset/
│
├── John/
│   ├── image1.jpg
│   ├── image2.jpg
│
├── Alice/
│   ├── image1.jpg
│   ├── image2.jpg
│
└── Bob/
    ├── image1.jpg
```

Each person's images should be stored in a separate folder named after the individual.

---

## 🐳 Docker

### Build Docker Image

```bash
docker build -t attendance-system .
```

### Run Container

```bash
docker run --rm attendance-system
```

> **Note:** Since the application uses the host webcam, additional configuration may be required when running inside Docker.

---

## ☸️ Kubernetes Deployment

Deploy using:

```bash
kubectl apply -f k8s/
```

Verify deployment:

```bash
kubectl get pods
kubectl get services
```

---

## 🗄 Database

The project stores attendance information in a SQLite database.

Example schema:

| Field | Description |
|-------|-------------|
| ID | Unique identifier |
| Name | Person's name |
| Date | Attendance date |
| Time | Attendance time |

---

## 🔍 Face Recognition Workflow

1. Capture webcam frame
2. Save temporary image
3. Compare with dataset images
4. Verify using DeepFace (FaceNet)
5. Identify user
6. Mark attendance
7. Store attendance in SQLite

---

## 📸 Screenshots

### Webcam Interface

(Add screenshot here)

### Attendance Database

(Add screenshot here)

### Docker Image

(Add screenshot here)

---

## 🚀 Future Enhancements

- FastAPI REST API
- PostgreSQL/MySQL integration
- JWT Authentication
- Role-based access control
- Face registration portal
- Email attendance reports
- Docker Compose support
- CI/CD with GitHub Actions
- Kubernetes Ingress
- Prometheus & Grafana monitoring
- Cloud deployment (AWS / Azure / GCP)

---

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch

```bash
git checkout -b feature/new-feature
```

3. Commit your changes

```bash
git commit -m "Add new feature"
```

4. Push the branch

```bash
git push origin feature/new-feature
```

5. Open a Pull Request

---

## 👨‍💻 Author

**Mohamed Athfan D**

GitHub: https://github.com/Athfan

---

## ⭐ Support

If you found this project useful, please consider giving it a ⭐ on GitHub.

---

## 📜 License

This project is licensed under the MIT License.

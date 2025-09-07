# Certificate Authenticity Checker

This project is a full-stack web app for uploading and analyzing certificates.  
It includes a **React frontend**, **FastAPI backend**, and **MongoDB database**, all containerized with Docker.

---

## 🚀 Quick Start

### 1. Prerequisites
- Install [Docker](https://docs.docker.com/get-docker/)
- Install [Docker Compose](https://docs.docker.com/compose/install/)

Verify installation:
```bash
docker --version
docker-compose --version
```

### 2. Clone / Download Project
Unzip or clone the project:
```bash
unzip certificate-auth-full.zip
cd certificate-auth-full
```

### 3. Environment Setup
Copy `.env.example` to `.env` in the backend folder:
```bash
cp backend/.env.example backend/.env
```

### 4. Run with Docker Compose
Start all services (frontend, backend, and MongoDB) with:
```bash
docker-compose up --build
```

### 5. Access the App
Once running, open in your browser:
- 🌐 **Frontend:** [http://localhost:3000](http://localhost:3000)
- 📘 **Backend API docs:** [http://localhost:8000/docs](http://localhost:8000/docs)
- 🗄 **MongoDB:** available at `localhost:27017` (connect with MongoDB Compass or `mongosh`)

---

## 📂 Project Structure
```
certificate-auth-full/
├── backend/          # FastAPI backend
│   ├── main.py
│   ├── requirements.txt
│   ├── Dockerfile
│   └── .env.example
├── frontend/         # React frontend
│   ├── src/
│   ├── package.json
│   └── Dockerfile
├── docker-compose.yml
└── README.md         # This file
```

---

## 🛠 Development (without Docker)
### Backend
```bash
cd backend
pip install -r requirements.txt
uvicorn main:app --reload --port 8000
```

### Frontend
```bash
cd frontend
npm install
npm start
```

---

## ✅ Notes
- Default database URL inside containers: `mongodb://mongo:27017`
- Replace `SECRET_KEY` in `.env` before production use
- Uploaded files are handled by FastAPI backend (saved to `/app/uploads` in the container)

Enjoy building! 🚀

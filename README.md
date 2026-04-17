# PlanMyWeek

A time-block based weekly planning application (work in progress).

---

## 🚧 Status

This project is currently in early development.
The backend is being built using FastAPI.

---

## 🧠 About

PlanMyWeek is a productivity app based on the **time-blocking method**, designed to help users plan and organize their weekly schedule.

The goal is to provide a seamless experience across:

* Mobile (Flutter)
* Web (React)
* Backend (FastAPI + PostgreSQL)

---

## 🛠️ Tech Stack

**Backend**

* Python (FastAPI)
* PostgreSQL

**Frontend (planned)**

* React (Web)
* Flutter (Mobile)

---

## 📁 Project Structure

```id="c1x8zt"
planmyweek/
└── backend/
    └── src/
      └── application/
      └── domain/
    
```

---

## ⚙️ Getting Started (Backend)

```id="g7n4qe"
cd apps/backend

# create virtual environment
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate

# install dependencies
pip install -r requirements.txt

# run server
uvicorn main:app --reload
```

---

## 📌 Roadmap

* [ ] Setup FastAPI project structure
* [ ] Design PostgreSQL database schema
* [ ] Implement authentication (JWT)
* [ ] Create time-block API
* [ ] Connect Flutter app
* [ ] Build React web interface

---

## 📄 License

MIT License

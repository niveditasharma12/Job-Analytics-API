# 🚀 Job Analytics API

## 📌 Overview

Job Analytics API is a backend web application built using Flask that provides REST APIs to manage and analyze job-related data. It supports secure authentication, database operations, and basic analytics on job datasets.

This project demonstrates backend development skills including API design, authentication, database integration, and data processing.

---

## 🛠️ Tech Stack

* **Language:** Python
* **Framework:** Flask
* **Database:** SQLite (for simplicity)
* **ORM:** SQLAlchemy
* **Authentication:** JWT (JSON Web Tokens)
* **Data Processing:** Pandas

---

## ✨ Features

* 🔐 User Registration & Login (JWT Authentication)
* 📡 RESTful APIs for job management
* ➕ Add, update, delete job records
* 📊 Job analytics (total jobs, average salary, location-wise distribution)
* 🗃️ Database integration using SQLAlchemy
* 🧮 Data processing using Pandas

---

## 📂 Project Structure

```
job-analytics-api/
│── app/
│   ├── models/
│   │     ├── user.py
│   │     ├── job.py
│   ├── routes/
│   │     ├── auth_routes.py
│   │     ├── job_routes.py
│── run.py
│── requirements.txt
│── README.md
```

---

## ⚙️ Installation & Setup

### 1️⃣ Clone the repository

```
git clone https://github.com/your-username/job-analytics-api.git
cd job-analytics-api
```

---

### 2️⃣ Create virtual environment

```
python -m venv venv
```

Activate:

* Windows:

```
venv\Scripts\activate
```

* Linux/Mac:

```
source venv/bin/activate
```

---

### 3️⃣ Install dependencies

```
pip install -r requirements.txt
```

---

### 4️⃣ Initialize Database

Run Python shell:

```
python
```

Then:

```
from run import app, db
from app.models.job import Job
from app.models.user import User

with app.app_context():
    db.create_all()
```

---

### 5️⃣ Run the application

```
python run.py
```

App will run at:

```
http://127.0.0.1:5000/
```

---

## 🔗 API Endpoints

### 🔐 Authentication

* `POST /register` → Register new user
* `POST /login` → Login and get JWT token

---

### 💼 Job APIs

* `POST /jobs` → Add job (Protected)
* `GET /jobs` → Get all jobs
* `GET /jobs/stats` → Get analytics

---

## 📊 Sample Request

### Register

```
POST /register
{
  "username": "test",
  "password": "123"
}
```

---

### Login

```
POST /login
```

---

### Add Job

```
POST /jobs
Authorization: Bearer <your_token>

{
  "title": "Data Analyst",
  "company": "ABC Corp",
  "location": "Mumbai",
  "salary": 60000
}
```

---

## 📈 Example Analytics Output

```
{
  "total_jobs": 3,
  "avg_salary": 75000,
  "jobs_by_location": {
    "Mumbai": 1,
    "Pune": 1,
    "Bangalore": 1
  }
}
```

---

## 🚀 Future Improvements

* Add frontend (React/Angular)
* Add search and filter APIs
* Deploy on cloud (AWS/GCP)
* Add role-based authentication

---

## 👩‍💻 Author

**Nivedita Sharma**

---

## ⭐ Show Your Support

If you like this project, give it a ⭐ on GitHub!

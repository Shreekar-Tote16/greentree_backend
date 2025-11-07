
# 🌿 GreenTree Backend Project
Final backend project submission for the GreenTree Internship — built using **Django REST Framework**, featuring clean API design, **Swagger documentation**, and **environment-based configuration**.

## 🚀 Project Overview

This backend application provides a **RESTful API** for managing applicant submissions for the GreenTree internship evaluation.  
It demonstrates key backend engineering skills, including:
- REST API design
- ORM-based data handling
- Environment configuration
- API documentation with Swagger
- Secure and modular Django project structure

---

## ✨ Features

- ✅ Django REST Framework-based CRUD API  
- ✅ Swagger UI for API visualization (`/swagger/`)  
- ✅ Supports file upload (single document per applicant)  
- ✅ Environment configuration via `.env`  
- ✅ Modular project structure for scalability  
- ✅ Ready to switch between SQLite and PostgreSQL  
- ✅ Django Admin panel for internal data management  

---

## 🧩 Tech Stack

| Component | Technology |
|------------|-------------|
| Framework | Django 5.2 |
| API Layer | Django REST Framework |
| Documentation | drf-yasg (Swagger UI) |
| Database | SQLite3 (default) or PostgreSQL |
| Environment Config | python-dotenv |
| Language | Python 3.10+ |

---

## 📂 Project Structure

```

greentree_backend/
│
├── greentree_backend/        # Main project settings
│   ├── settings.py
│   ├── urls.py
│   ├── wsgi.py
│
├── api/                      # Main app
│   ├── models.py
│   ├── serializers.py
│   ├── views.py
│   ├── urls.py
│
├── media/                    # Uploaded files
├── requirements.txt          # Python dependencies
├── .env                      # Environment variables
└── manage.py                 # Entry point

````

---

## ⚙️ Setup & Installation

### 1️⃣ Clone the Repository
```bash
git clone https://github.com/<your-username>/greentree_backend.git
cd greentree_backend
````

### 2️⃣ Create & Activate Virtual Environment

```bash
python -m venv venv
venv\Scripts\activate      # For Windows
# OR
source venv/bin/activate   # For Linux/Mac
```

### 3️⃣ Install Dependencies

```bash
pip install -r requirements.txt
```

### 4️⃣ Configure Environment

Create a `.env` file in the root directory:

```
DEBUG=True
SECRET_KEY=your_secret_key
ALLOWED_HOSTS=127.0.0.1,localhost
DATABASE_URL=sqlite:///db.sqlite3
```

> 💡 To use PostgreSQL, replace `DATABASE_URL` with:
>
> ```
> DATABASE_URL=postgres://postgres:yourpassword@localhost:5432/greentree_db
> ```

### 5️⃣ Run Migrations

```bash
python manage.py makemigrations
python manage.py migrate
```

### 6️⃣ Create Superuser

```bash
python manage.py createsuperuser
```

### 7️⃣ Run Development Server

```bash
python manage.py runserver
```

Server will run at:
👉 [http://127.0.0.1:8000/](http://127.0.0.1:8000/)

---

## 📚 API Documentation

Swagger UI is available at:
👉 **[http://127.0.0.1:8000/swagger/](http://127.0.0.1:8000/swagger/)**

Example Endpoints:

| Endpoint                | Method   | Description          |
| ----------------------- | -------- | -------------------- |
| `/api/applicants/`      | `GET`    | List all applicants  |
| `/api/applicants/`      | `POST`   | Create new applicant |
| `/api/applicants/<id>/` | `GET`    | Retrieve applicant   |
| `/api/applicants/<id>/` | `PUT`    | Update applicant     |
| `/api/applicants/<id>/` | `DELETE` | Delete applicant     |

---

## 🗃️ Models Example

```python
class Applicant(models.Model):
    full_name = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    phone = models.CharField(max_length=15)
    resume = models.FileField(upload_to='documents/')
    created_at = models.DateTimeField(auto_now_add=True)
```

---

## 🧰 Useful Commands

| Command                            | Description                         |
| ---------------------------------- | ----------------------------------- |
| `python manage.py runserver`       | Start local development server      |
| `python manage.py createsuperuser` | Create admin user                   |
| `python manage.py makemigrations`  | Generate migration files            |
| `python manage.py migrate`         | Apply database migrations           |
| `python manage.py collectstatic`   | Collect static files for deployment |

---

## 🚀 Deployment (Optional - Windows + NGINX)

1. Build static files:

```bash
python manage.py collectstatic
```

2. Configure NGINX to point to the Django WSGI app.
3. Ensure environment variables are set properly in `.env`.

---

## ✅ Submission Notes

Before submitting:

* Push your code to GitHub with a **public repository**
* Ensure `requirements.txt`, `.env.example`, and `README.md` are included
* Verify the project runs locally using `python manage.py runserver`

---

## 👤 Author

**Name:** Shreekar Tote
**LinkedIn:** [www.linkedin.com/in/shreekar-tote-aa969a224](https://www.linkedin.com/in/shreekar-tote-aa969a224)
**GitHub:** [github.com/shreekartote](https://github.com/shreekartote)

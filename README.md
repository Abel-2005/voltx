# ⚡ VoltX – Django E-Commerce Platform

VoltX is a full-stack **Django-based e-commerce web application** with user authentication, OTP login, product management, order tracking, and a **custom-built admin dashboard**.

This project demonstrates real-world Django concepts including authentication, database integration, file uploads, and role-based access.

---

## 🌟 Features

### 👤 User Features
- ✅ User Registration with Email Confirmation
- 🔐 Login using Username & Password
- 🔢 OTP Login via Email
- 👤 User Profile with Profile Picture
- 🛍 Browse Products (Collections)
- ⚡ Buy Now & Place Orders
- 📦 View Order History (My Orders)
- 🚪 Logout

### 🛠 Admin Features (Custom Admin Panel)
- 🔑 Admin Login (Separate from Django Admin)
- 📊 Admin Dashboard
- ➕ Add Products (with Image Upload)
- 👁 View Products
- 👥 View Registered Users
- 📋 View Orders (Who ordered what)
- 🚪 Admin Logout

---

## 🧰 Tech Stack

- **Backend:** Django 5.x
- **Frontend:** HTML, CSS (Custom styling)
- **Database:** MySQL
- **Authentication:** Django Auth + OTP
- **Email Service:** Gmail SMTP
- **Version Control:** Git & GitHub

---

## 📁 Project Structure

shop/
│
├── admins/ # Admin app (products, orders, dashboard)
│ ├── models.py
│ ├── views.py
│ └── urls.py (handled in project urls)
│
├── main/ # Main app (home, collections)
│ ├── models.py
│ └── views.py
│
├── userapps/ # User app (auth, profile, orders)
│ ├── models.py
│ ├── views.py
│ └── signals.py
│
├── templates/ # HTML templates
│ ├── nav.html
│ ├── login.html
│ ├── register.html
│ ├── profile.html
│ └── admin/
│
├── static/ # Static files (CSS, images)
│
├── media/ # Uploaded images (ignored in Git)
│
├── shop/ # Project settings
│ ├── settings.py
│ ├── urls.py
│ └── wsgi.py
│
├── manage.py
├── .env # Environment variables (not pushed)
├── .gitignore
└── README.md


---

## ⚙️ Setup Instructions

### 1️⃣ Clone the Repository
```bash
git clone https://github.com/<your-username>/voltx.git
cd voltx
```
2️⃣ Create & Activate Virtual Environment
```
python -m venv env
env\Scripts\activate   # Windows
```
3️⃣ Install Dependencies
```
pip install django mysqlclient python-dotenv
```
🛢 Database Setup (MySQL)
🔹 Create Database
```
CREATE DATABASE voltx;
```
🔹 Create .env File
Create a .env file in the project root (shop/) and add:
```
SECRET_KEY=your_secret_key
DEBUG=True

DB_NAME=voltx
DB_USER=root
DB_PASSWORD=your_mysql_password
DB_HOST=127.0.0.1
DB_PORT=3306

EMAIL_HOST_USER=your_email@gmail.com
EMAIL_HOST_PASSWORD=your_gmail_app_password
⚠️ .env is ignored in Git for security reasons.
```

🔹 Apply Migrations
```
python manage.py makemigrations
python manage.py migrate
```
🔹 Run Server
```
python manage.py runserver
```
Visit 👉 http://127.0.0.1:8000/


🔐 Security Notes
.env file is not pushed to GitHub

Database credentials are stored securely

Uploaded media files are excluded from version control

Admin panel is custom-built, not Django’s default admin

🎓 Academic Purpose
This project was developed as an academic submission to demonstrate:

Django MVC architecture

Authentication & Authorization

Database integration with MySQL

File upload handling

Role-based access (User / Admin)

Real-world project structure

🚀 Future Enhancements
🛒 Cart functionality

💳 Online payment gateway

📊 Sales analytics for admin

⭐ Product reviews & ratings

📱 Responsive mobile design

👨‍💻 Author
Abel B Varughese
Django | Full-Stack Development
Academic Project


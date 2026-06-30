# 🛍️ Product Management System

A Product Management System developed using **Python**, **Django**, **Bootstrap 5**, and **SQLite3**. This application allows users to register, log in, create a profile, and perform complete product management operations with a user-friendly interface.

---

## 📌 Features

### 👤 User Authentication
- User Registration (Signup)
- User Login
- User Logout
- Forgot Password Page (UI)

### 👤 User Profile
- Create Profile
- Update Profile
- Upload Profile Image
- View Profile Details

### 📦 Product Management
- Add Product
- View All Products
- View Product Details
- Update Product
- Delete Product
- Upload Product Image

### 🔍 Additional Features
- Search Products
- Filter Products by Category
- Pagination
- Authentication & Authorization
- Responsive Bootstrap 5 Interface

---

## 🛠️ Technologies Used

- Python 3
- Django 6
- HTML5
- CSS3
- Bootstrap 5
- SQLite3

---

## 📁 Project Structure

```
product_management/
│
├── accounts/
│   ├── migrations/
│   ├── forms.py
│   ├── models.py
│   ├── urls.py
│   ├── views.py
│   └── admin.py
│
├── products/
│   ├── migrations/
│   ├── forms.py
│   ├── models.py
│   ├── urls.py
│   ├── views.py
│   └── admin.py
│
├── media/
│
├── product_management/
│   ├── settings.py
│   ├── urls.py
│   └── ...
│
├── templates/
│   ├── accounts/
│   ├── products/
│   └── base.html
│
├── manage.py
├── requirements.txt
├── .gitignore
└── README.md
```

---

## 🚀 Installation

### 1. Clone the Repository

```bash
git clone https://github.com/your-github-username/product_management.git
```

### 2. Open the Project Folder

```bash
cd product_management
```

### 3. Create a Virtual Environment

```bash
python -m venv venv
```

### 4. Activate the Virtual Environment (Windows)

```bash
venv\Scripts\activate
```

### 5. Install Required Packages

```bash
pip install -r requirements.txt
```

### 6. Apply Database Migrations

```bash
python manage.py migrate
```

### 7. Run the Development Server

```bash
python manage.py runserver
```

Open your browser and visit:

```
http://127.0.0.1:8000/
```

---

## 💻 Main Functionalities

### Authentication
- Secure User Signup
- User Login
- User Logout

### Profile
- Create User Profile
- Update Profile Information
- Upload Profile Picture

### Product
- Add New Product
- Edit Existing Product
- Delete Product
- View Product Details
- Search Products
- Filter by Category
- Pagination

---

## 🗄️ Database

- SQLite3

---


## 👩‍💻 Author

**Dharvi Prajapati**

GitHub: https://github.com/dharviprajapati60-commits

LinkedIn: https://www.linkedin.com/in/dharvi-prajapati-585b86405

## 📚 Future Enhancements

- Email Verification
- Password Reset via Email
- Product Dashboard
- Export Products to Excel/PDF
- Product Categories Model
- Admin Dashboard
- User Roles (Admin/User)

---


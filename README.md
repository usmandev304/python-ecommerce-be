# 🛍️ E-commerce Admin Dashboard API

This project delivers a robust backend API for an E-commerce Admin Dashboard built using FastAPI and Python. Designed for e-commerce administrators, it provides tools to track sales, monitor inventory, and manage product listings. It connects to a MySQL database and includes a demo data script for testing and visualization.

---

## 🚀 Core Features

* **Sales Insights**

  * Fetch and filter sales data by date, product, or category.
  * View revenue trends over time (daily, weekly, monthly, yearly).
  * Compare revenue performance across timeframes and product categories.

* **Inventory Tracking**

  * View real-time inventory levels with low-stock alerts.
  * Update product stock and monitor inventory changes.

* **Product Management**

  * Add new products and organize them into categories.

---

## 🛠️ Getting Started

### Requirements

* Python 3.8 or higher
* MySQL Server (must be running)
* Git (for cloning the project)

---

### 📦 Installation Guide

1. **Clone the Repository**

   ```bash
   git clone <your-repository-url>
   cd ecomm_dashboard
   ```

2. **Create & Activate Virtual Environment**

   ```bash
   python3 -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install Dependencies**
   Make sure you’re in the project root (`ecomm_dashboard/`):

   ```bash
   pip install -r requirements.txt
   ```

4. **Set Up Environment Variables**

   * Create a `.env` file at the project root.
   * You can use `.env.example` as a reference or create one manually:

     ```env
     DATABASE_URL=mysql+mysqlconnector://<username>:<password>@localhost/ecomm_db
     ```
   * Replace `<username>` and `<password>` with your actual MySQL credentials.
   * Ensure the database `ecomm_db` exists. Create it if needed:

     ```sql
     CREATE DATABASE ecomm_db;
     ```

5. **Initialize the Database**
   Run this command from the root directory to set up tables:

   ```bash
   python -c "from app.database import Base, engine; Base.metadata.create_all(bind=engine)"
   ```

6. **(Optional) Load Demo Data**
   To populate the database with example data, run:

   ```bash
   python demo_data.py
   ```

7. **Start the API Server**
   Use Uvicorn to launch the FastAPI app:

   ```bash
   uvicorn app.main:app --reload
   ```

   * Access the API at: `http://127.0.0.1:8000`
   * Swagger docs: `http://127.0.0.1:8000/docs`
   * ReDoc docs: `http://127.0.0.1:8000/redoc`

---

### 🧾 Dependency Overview

All dependencies are listed in `requirements.txt`. Key packages include:

* `fastapi` – API framework
* `sqlalchemy` – ORM for database interaction
* `mysql-connector-python` – MySQL database driver
* `uvicorn` – ASGI server for FastAPI
* `python-dotenv` – Load environment variables from `.env`

Install all dependencies using:

```bash
pip install -r requirements.txt
```

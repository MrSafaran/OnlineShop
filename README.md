# OnlineShop (HilyLand)

A full-stack e-commerce web application built with **React**, **Django REST Framework**, and **PostgreSQL**.

## Features

* Product catalog with category filtering (`boy` / `girl`) and dedicated product detail pages
* User registration and login using token-based authentication (`TokenAuthentication`)
* Persistent shopping cart (`localStorage`) with order checkout saved to PostgreSQL
* Contact Us form and newsletter subscription persisted to the database
* Django Admin panel (`/admin/`) for managing products, orders, users, contact messages, and subscribers

## Project Structure

```text
OnlineShop-Django/
├── backend/             # Django & DRF REST API
├── frontend/            # React single-page application
├── docker-compose.yml   # Local PostgreSQL container setup
├── .gitignore           # Unified Git ignore rules
└── README.md
```

## 1. Database Setup (PostgreSQL)

### Option A: Using Docker (Recommended)

Run the following command from the project root to start PostgreSQL:

```bash
docker compose up -d
```

### Option B: Local PostgreSQL Installation

Create a database named `onlineshop_db`:

```sql
CREATE DATABASE onlineshop_db;
```

## 2. Environment Variables

Create `backend/.env` from `backend/.env.example` (required for both Docker and local PostgreSQL):

* **macOS / Linux:** `cp backend/.env.example backend/.env`
* **Windows (CMD):** `copy backend\.env.example backend\.env`

| Variable | Location | Default / Example | Description |
| :--- | :--- | :--- | :--- |
| `DJANGO_SECRET_KEY` | `backend/.env` | `change-me-in-production` | Django cryptographic signing key |
| `DJANGO_DEBUG` | `backend/.env` | `True` | Enables debug mode (`False` in production) |
| `DB_NAME` | `backend/.env` | `onlineshop_db` | PostgreSQL database name |
| `DB_USER` | `backend/.env` | `postgres` | PostgreSQL username |
| `DB_PASSWORD` | `backend/.env` | `postgres` | PostgreSQL password |
| `DB_HOST` | `backend/.env` | `localhost` | PostgreSQL host |
| `DB_PORT` | `backend/.env` | `5432` | PostgreSQL port |
| `REACT_APP_API_URL` | `frontend/.env` *(optional)* | `http://127.0.0.1:8000/api` | Backend API base URL for React |

## 3. Backend Setup (Django)

Open a terminal and navigate to `backend/`:

```bash
cd backend
python -m venv venv
```

Activate the virtual environment:

* **Windows (PowerShell):** `.\venv\Scripts\Activate.ps1`
* **Windows (CMD):** `venv\Scripts\activate.bat`
* **macOS / Linux:** `source venv/bin/activate`

Install dependencies, apply migrations, seed sample products, and start the server:

```bash
pip install -r requirements.txt
python manage.py migrate
python manage.py seed_products
python manage.py createsuperuser
python manage.py runserver
```

The backend runs at `http://127.0.0.1:8000` and the Django Admin panel is available at `http://127.0.0.1:8000/admin/`.

### API Endpoints

* `GET /api/products/` — List all products (supports `?category=boy` or `?category=girl`)
* `GET /api/products/<id>/` — Retrieve product details
* `POST /api/auth/signup/` — Register a new user
* `POST /api/auth/login/` — Authenticate user and return token
* `GET, POST /api/orders/` — List user orders / create a new order
* `POST /api/contact/` — Submit a contact message
* `POST /api/newsletter/` — Subscribe to the newsletter

## 4. Frontend Setup (React)

Open a second terminal and navigate to `frontend/`:

```bash
cd frontend
npm install
npm start
```

*(If you encounter peer dependency conflicts, run `npm install --legacy-peer-deps`.)*

The frontend opens at `http://localhost:3000`.
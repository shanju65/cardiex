# Cardiex Backend Phase 1

This is the backend for Cardiex, built with FastAPI, PostgreSQL/SQLite, and SQLAlchemy.

## 🚀 Setup & Run

1.  **Create Virtual Environment** (Recommended):
    ```bash
    python -m venv venv
    # Windows
    venv\Scripts\activate
    # Mac/Linux
    source venv/bin/activate
    ```

2.  **Install Dependencies**:
    ```bash
    pip install -r requirements.txt
    ```

3.  **Run the Server**:
    ```bash
    uvicorn main:app --reload
    ```
    server will start at `http://127.0.0.1:8000`

## 📚 API Documentation

Once running, visit:
- **Swagger UI**: [http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs)
- **ReDoc**: [http://127.0.0.1:8000/redoc](http://127.0.0.1:8000/redoc)

## 🧪 Testing with Postman/cURL

See `test_payloads.json` for example JSON bodies.

### 1. Register
**POST** `/auth/register`

### 2. Login
**POST** `/auth/login`
- Returns an `access_token`.
- Click "Authorize" in Swagger UI and enter `Bearer <access_token>` (or just the token depending on the UI prompt, usually just the token value if using `OAuth2PasswordBearer` scheme correctly in swagger).

### 3. Create Health Profile
**POST** `/health-profile/`
- Requires Authentication.

### 4. Calculate Risk
**POST** `/calculate-risk`
- Requires Authentication.

## 🗂 Project Structure
- `main.py`: Entry point.
- `database.py`: DB connection.
- `models.py`: SQLAlchemy tables.
- `schemas.py`: Pydantic models.
- `auth.py`: JWT & Auth logic.
- `risk_engine.py`: Cardiac risk scoring logic.
- `routers/`: API endpoints separated by concern.

# MagicBricks Clone: Property Search Application

A modern, full-stack property search application modeled after MagicBricks.com. This application allows users to search for premium properties (Flats and Houses) across Bangalore and Mumbai, filtering by transaction type (Buy/Rent) and budget limits. 

## Features
- **Dynamic Property Search**: Filter properties dynamically by city, transaction type, property type, and budget.
- **Premium UI**: Modern React interface featuring custom variables, glassmorphism UI elements, micro-animations, and responsive property cards.
- **Mock Data Ready**: The application comes pre-loaded with 20 mock properties (10 in Bangalore, 10 in Mumbai).

## Technology Stack
- **Frontend**: React (Vite), Vanilla CSS, Lucide Icons, Axios.
- **Backend**: Python, FastAPI, SQLAlchemy, Pydantic.
- **Database**: SQLite.

---

## Getting Started

### 1. Backend Setup

The backend is built with FastAPI and runs on `http://localhost:8000`.

**Prerequisites:** Python 3.8+

1. Navigate to the backend directory:
   ```bash
   cd backend
   ```
2. Create and activate a virtual environment:
   ```bash
   python -m venv venv
   
   # On Windows:
   .\venv\Scripts\Activate.ps1
   # On macOS/Linux:
   source venv/bin/activate
   ```
3. Install the required dependencies:
   ```bash
   pip install -r requirements.txt
   ```
4. Initialize the database and populate mock data:
   ```bash
   python init_db.py
   ```
5. Start the backend server:
   ```bash
   uvicorn main:app --reload --port 8000
   ```
   *The interactive API documentation is available at [http://localhost:8000/docs](http://localhost:8000/docs).*

---

### 2. Frontend Setup

The frontend is built with React (Vite) and runs on `http://localhost:5173`.

**Prerequisites:** Node.js (v18+)

1. Navigate to the frontend directory:
   ```bash
   cd frontend
   ```
2. Install the required dependencies:
   ```bash
   npm install
   ```
3. Start the development server:
   ```bash
   npm run dev
   ```
4. Open your browser and navigate to the provided local URL (usually [http://localhost:5173/](http://localhost:5173/)) to view the application.

---

## API Endpoints

- `GET /properties`
  - Fetches properties based on search query parameters.
  - **Query Parameters:**
    - `city` (string, optional)
    - `transaction_type` (string: "buy", "rent", optional)
    - `property_type` (string: "flat", "house", optional)
    - `max_price` (integer, optional)

# Workout Tracker 🏋️‍♂️

A full-stack web application designed to help users track their workouts, exercises, and progress. 

## 🛠️ Tech Stack

**Frontend:**
- React (with TypeScript)
- Vite
- Axios (for API requests)
- React Router (for navigation)
- Tailwind CSS / Vanilla CSS (for styling)

**Backend:**
- Python 3
- FastAPI
- SQLAlchemy (ORM)
- SQLite (Current Database)
- PyJWT (for Authentication)

---

## 🚀 Getting Started

Follow these steps to set up the project locally on your machine.

### 1. Clone the repository

```bash
git clone https://github.com/Abhijeetkur/Workout-Tracker.git
cd Workout-Tracker
```

### 2. Backend Setup

The backend is built with FastAPI and runs on Python.

```bash
# Navigate to the backend directory
cd backend

# Create a virtual environment
python -m venv venv

# Activate the virtual environment
# On Windows:
.\venv\Scripts\Activate.ps1
# On macOS/Linux:
source venv/bin/activate

# Install the required dependencies
pip install -r requirements.txt

# Start the backend server
uvicorn app.main:app --reload
```

The API will now be running at [http://localhost:8000](http://localhost:8000). 
You can view the interactive API documentation at [http://localhost:8000/docs](http://localhost:8000/docs).

### 3. Frontend Setup

The frontend is built with React, TypeScript, and Vite.

```bash
# Open a new terminal and navigate to the frontend directory
cd frontend

# Install dependencies
npm install

# Start the frontend development server
npm run dev
```

The frontend will start running, usually at [http://localhost:5173](http://localhost:5173).

---

## 📁 Project Structure

```text
Workout-Tracker/
│
├── backend/               # FastAPI backend
│   ├── app/               # Main application code, database ops, endpoints, etc.
│   ├── requirements.txt   # Python dependencies
│   └── venv/              # Python virtual environment (ignored in git)
│
├── frontend/              # React frontend
│   ├── src/               # React components, pages, context, and styles
│   ├── public/            # Static assets
│   ├── package.json       # Node.js dependencies and scripts
│   └── vite.config.ts     # Vite configuration
│
└── .gitignore             # Global git ignores
```

## 🔒 Environment Variables
Make sure you create a `config.py` in your backend or set up an `.env` file to manage secret keys and database URLs safely. These should be kept local and stay out of version control.

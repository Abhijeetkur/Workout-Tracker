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

To run the backend, you'll need a configuration file. You can find an example configuration located at `backend/app/config.example.py`.

Copy this file to create your own local active configuration:

```bash
cd backend/app/
cp config.example.py config.py
```
*(Make sure to update the database URL and keys inside `config.py` to match your local setup. This file is ignored by git to keep your secrets safe!)*

---

## 🔮 Future Plans

We have exciting plans to expand the Workout Tracker ecosystem to include seamless multi-device support:

- 📱 **Mobile App (Smartphone)**: A dedicated mobile application (potentially built in React Native or Flutter) to allow users to log their workouts directly on their phones.
- ⌚ **Smartwatch Integration**: A companion app for smartwatches to track activities in real-time right from your wrist!

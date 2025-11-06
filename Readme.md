# To-Do App (Django + Vue)

A full-stack to-do list application built with:
- **Backend:** Django REST Framework  
- **Frontend:** Vue 3 + Vite + Axios

---

## Setup Instructions

### 1. Clone the Repository
```bash
git clone https://github.com/Ernest-Macharia/to-do-app-live-interview.git
cd to-do-app-live-interview

Backend Setup
cd todo-backend
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
python manage.py makemigrations
python manage.py migrate
python manage.py runserver

3️⃣ Frontend Setup
bash
cd todo-frontend
npm install
npm run dev
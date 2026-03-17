# Running the Project

Follow these steps to run the system.

---

## 1. Prerequisites

Make sure you have:

* Python 3.10+
* Node.js (v18+)
* npm

---

## 2. Setup Backend

From the project root:

cd backend

Create environment file:

Copy-Item .env.example .env

Activate virtual environment:

..venv\Scripts\activate

Install dependencies (if needed):

pip install -r requirements.txt

---

## 3. Run Backend

python -m uvicorn open_webui.main:app --host 0.0.0.0 --port 8080

Backend will run on:

http://localhost:8080

---

## 4. Setup Frontend

From the project root:

npm install

---

## 5. Run Frontend

npm run dev

Frontend will run on:

http://localhost:5173

---

## 6. Admin Panel

Admin pages:

* Audit Logs → /admin/audit
* License Status → /admin/license

---

## 7. Notes

* First registered user becomes admin (depending on setup)
* Make sure backend is running before starting frontend

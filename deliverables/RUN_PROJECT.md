# Running the Project

Follow these steps to run the system from a clean clone.

---

## 1. Prerequisites

Make sure you have:

- Python 3.11
- Node.js (v18+)
- npm

---

## 2. Setup Backend

From the project root:

cd backend

Create environment file:

Copy-Item ..\.env.example .env

Create virtual environment:

py -3.11 -m venv .venv

Activate virtual environment:

.\.venv\Scripts\activate

Install dependencies:

pip install -r requirements.txt

Create backend data folder if it does not exist:

New-Item -ItemType Directory -Force data

---

## 3. Run Backend

python -m uvicorn open_webui.main:app --host 0.0.0.0 --port 8080

---

## 4. Setup Frontend

From the project root:

npm install

If the frontend build runs out of memory on Windows PowerShell, use:

$env:NODE_OPTIONS="--max-old-space-size=4096"

Build the frontend:

npm run build

---

## 5. Access the System

Open the system from:

http://localhost:8080

---

## 6. Admin Panel

Admin pages:

- Audit Logs → /admin/audit
- License Status → /admin/license

---

## 7. Notes

- First registered user becomes admin
- The system uses a local license file to limit the number of users
- Audit logs record signup activity and license limit violations
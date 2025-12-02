# Sample Project: FastAPI + MongoDB + React (Vite)

## 📁 Project Structure

```
sample-project/
│
├── backend/
│   ├── main.py
│   ├── db.py
│   ├── models.py
│   ├── crud.py
│   ├── requirements.txt
│
├── frontend/   (React + Vite)
│   ├── index.html
│   ├── src/
│   │   ├── App.jsx
│   │   ├── components/
│   │   │   ├── UserForm.jsx
│   │   │   ├── UserList.jsx
│   │   ├── api.js
│   ├── package.json
│
└── README.md
```

---

## 🌟 Features
- **Backend**: [FastAPI](https://fastapi.tiangolo.com/) + [MongoDB (motor async)](https://motor.readthedocs.io/)
- **Frontend**: [React](https://react.dev/) (Vite)
- **Deployment**: NGINX + Gunicorn + Uvicorn Workers
- **API Prefix**: `/api`
- **Beginner-friendly, full integration, deployable as-is**

---

## 🚀 Quickstart (Development)

### 1. Clone Repository

```bash
git clone <this-repo-url>
cd sample-project
```

### 2. Backend Setup

```bash
cd backend
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
pip install -r requirements.txt
```

Create a `.env` file (optional for connection string override):
```
MONGODB_URL=mongodb://localhost:27017
```

Start backend (dev mode):
```bash
uvicorn main:app --reload
```

### 3. Frontend Setup

```bash
cd ../frontend
npm install
npm run dev
```

---

## 📝 API Overview

- `GET /api/` → `{ "message": "API working" }`
- `POST /api/users` → Create user (body: `{ "name", "email" }`)
- `GET /api/users` → Get all users

---

# 🖥️ VPS Deployment Guide

Below instructions assume **Ubuntu 22.04** on your VPS.

---
## 1. Install MongoDB

```bash
sudo apt update
sudo apt install -y gnupg curl
curl -fsSL https://pgp.mongodb.com/server-6.0.asc | \
  sudo gpg -o /usr/share/keyrings/mongodb-server-6.0.gpg --dearmor
sudo tee /etc/apt/sources.list.d/mongodb-org-6.0.list <<EOF
deb [signed-by=/usr/share/keyrings/mongodb-server-6.0.gpg] https://repo.mongodb.org/apt/ubuntu jammy/mongodb-org/6.0 multiverse
EOF
sudo apt update
sudo apt install -y mongodb-org
sudo systemctl enable mongod
sudo systemctl start mongod
# check status
systemctl status mongod
```

---
## 2. Backend Deployment (Gunicorn + Uvicorn Workers)

**Install requirements:**
```bash
sudo apt install python3-pip python3-venv
cd /var/www/sample-project/backend
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
deactivate
```

**Create systemd service:**

`/etc/systemd/system/sample.service`:

```
[Unit]
Description=FastAPI app with Gunicorn/Uvicorn
After=network.target

[Service]
User=www-data
Group=www-data
WorkingDirectory=/var/www/sample-project/backend
Environment="MONGODB_URL=mongodb://localhost:27017"
ExecStart=/var/www/sample-project/backend/venv/bin/gunicorn main:app \
    -k uvicorn.workers.UvicornWorker \
    -b 127.0.0.1:8000 \
    --workers 2
Restart=always

[Install]
WantedBy=multi-user.target
```

Start and enable:
```bash
sudo systemctl daemon-reload
sudo systemctl start sample
sudo systemctl enable sample
sudo systemctl status sample
```

---
## 3. Frontend Deployment (React build)

```bash
cd /var/www/sample-project/frontend
npm install
npm run build
```

---
## 4. Install & Configure NGINX

```bash
sudo apt install nginx
```

`/etc/nginx/sites-available/sample`:

```
server {
    listen 80;
    server_name your-domain.com;

    root /var/www/sample-project/frontend/dist;
    index index.html index.htm;

    location /api/ {
        proxy_pass http://127.0.0.1:8000/;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto $scheme;
    }

    location / {
        try_files $uri /index.html;
    }
}
```

Enable site and reload nginx:
```bash
sudo ln -s /etc/nginx/sites-available/sample /etc/nginx/sites-enabled/
sudo nginx -t
sudo systemctl reload nginx
```

---
## 5. HTTPS Setup (Certbot)

```bash
sudo apt install certbot python3-certbot-nginx
sudo certbot --nginx -d your-domain.com
```

Follow the prompts to obtain and install SSL.

---
## Done!

- Frontend: https://your-domain.com
- Backend API: https://your-domain.com/api/

---

# ℹ️ Notes
- Change `your-domain.com` to your actual domain name.
- The backend runs only on localhost (proxied from NGINX).
- All config/user/service files assume `/var/www/sample-project` as project root. Change as you wish.
- See the backend `.env` for overriding DB connection.
- Use `systemctl` to start/stop/restart services as needed.

---

# Developed by GPT-4 — Enjoy your full-stack learning app!

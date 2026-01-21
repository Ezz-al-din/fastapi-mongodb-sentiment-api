# FastAPI Message & Sentiment Analysis API

This project is a **FastAPI REST API** that allows users to store messages in **MongoDB**, analyze their **sentiment**, and retrieve or search messages efficiently.

The application uses **FastAPI**, **Motor (async MongoDB driver)**, and **Uvicorn**.

---

## 🚀 Features

- Add messages with optional metadata (name, age, class, subject)
- Automatic **sentiment analysis** (positive / negative)
- Retrieve messages with pagination
- Search messages by text
- Analyze sentiment by:
  - All messages
  - Class
  - Subject
- Clear all messages from the database
- Fully asynchronous (FastAPI + Motor)

---

## 🧰 Tech Stack

- **Python 3.9+**
- **FastAPI**
- **Uvicorn**
- **MongoDB**
- **Motor (Async MongoDB Driver)**
- **Pydantic**

---

## 📁 Project Structure

```
.
├── main.py
├── requirements.txt
├── .gitignore
└── README.md
```

---

## 📦 Installation

### 1️⃣ Clone the repository

```bash
git clone https://github.com/your-username/your-repo-name.git
cd your-repo-name
```

---

### 2️⃣ Create a virtual environment (recommended)

```bash
python -m venv venv
source venv/bin/activate   # Linux / macOS
venv\Scripts\activate      # Windows
```

---

### 3️⃣ Install dependencies

```bash
pip install -r requirements.txt
```

**requirements.txt**
```
fastapi
uvicorn
motor
```


---

## 🗄️ MongoDB Setup

You can use **MongoDB locally** or **MongoDB Atlas (cloud)**.

---

## 🔹 Option 1: Local MongoDB

### 1️⃣ Install MongoDB
- Download from: https://www.mongodb.com/try/download/community
- Install MongoDB Community Server

### 2️⃣ Start MongoDB

```bash
mongod
```

(Default port: `27017`)

### 3️⃣ Local MongoDB URI

```
mongodb://localhost:27017
```

Example with database name:
```
mongodb://localhost:27017/studentsDB
```

---

## 🔹 Option 2: MongoDB Atlas (Remote / Cloud)

### 1️⃣ Create an Atlas Account
- Go to: https://www.mongodb.com/atlas
- Sign up / log in

### 2️⃣ Create a Cluster
- Click **Build a Database**
- Choose **Free (M0)**
- Select a cloud provider & region
- Create the cluster

### 3️⃣ Create a Database User
- Username & password
- Save the password ⚠️

### 4️⃣ Allow Network Access
- Add IP Address:
  - `0.0.0.0/0` (for development)

### 5️⃣ Get Connection String
- Click **Connect**
- Choose **Drivers**
- Copy the URI

Example:
```
mongodb+srv://username:password@cluster0.xxxxx.mongodb.net/studentsDB?retryWrites=true&w=majority
```

Replace:
- `username`
- `password`
- `studentsDB`

---


## ⚙️ Environment Variables

This project requires a MongoDB connection string.

Create an environment variable called **MONGO_URI**:

### Linux / macOS
```bash
export MONGO_URI="your_mongodb_connection_string"
```

### Windows (PowerShell)
```powershell
$env:MONGO_URI= "your_mongodb_connection_string"
```

---

## ▶️ Running the Application

Start the FastAPI server:

```bash
uvicorn main:app --reload
```

Open your browser at:
```
http://127.0.0.1:8000
```

Interactive API docs:
- Swagger UI: http://127.0.0.1:8000/docs
- ReDoc: http://127.0.0.1:8000/redoc

---

## 📌 API Endpoints

### Root
- `GET /` – Welcome message

### Messages
- `POST /messages` – Add a new message
- `GET /messages` – Get messages (pagination supported)
- `DELETE /messages` – Delete all messages

### Search
- `GET /search?query=text` – Search messages by text

### Analysis
- `GET /analyze` – Analyze overall sentiment
- `GET /analyze?group_by=class` – Analyze by class
- `GET /analyze?group_by=subject` – Analyze by subject

---

## 🧠 Sentiment Analysis Logic

Sentiment is determined using simple keyword matching:

- **Positive words**: `good`, `great`, `amazing`, `fun`, `excellent`, `awesome`
- Otherwise → **negative**

---

## 🔐 Security Notes

- Do NOT hardcode credentials
- Use environment variables for secrets
- Add `.env` to `.gitignore` if used

---

## 📝 License

This project is for educational and learning purposes.

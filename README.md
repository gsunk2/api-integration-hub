# REST API Integration Hub 🔗

> A REST API that transforms data between **JSON, XML and CSV** formats.
> Built with FastAPI — similar to enterprise DataWeave integrations at Cognizant.

[![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://python.org)
[![FastAPI](https://img.shields.io/badge/FastAPI-009688?style=for-the-badge&logo=fastapi&logoColor=white)](https://fastapi.tiangolo.com)
[![Render](https://img.shields.io/badge/Deployed%20on-Render-46E3B7?style=for-the-badge&logo=render&logoColor=white)](https://api-integration-hub-hr30.onrender.com/docs)
[![Status](https://img.shields.io/badge/Status-Live-brightgreen?style=for-the-badge)]()

## 🌐 Live Demo
👉 **[Try the API here](https://api-integration-hub-hr30.onrender.com/docs)**
> First load may take 30–50 seconds (free plan)

---

## 👩‍💻 Author

**Geetha Prasanna Sunkara** — MuleSoft Developer & Data Scientist

[![LinkedIn](https://img.shields.io/badge/LinkedIn-0A66C2?style=flat-square&logo=linkedin&logoColor=white)](https://www.linkedin.com/in/sunkara-geetha-prasanna/)
[![GitHub](https://img.shields.io/badge/GitHub-181717?style=flat-square&logo=github&logoColor=white)](https://github.com/gsunk2)
[![Portfolio](https://img.shields.io/badge/Portfolio-FF5722?style=flat-square&logo=githubpages&logoColor=white)](https://gsunk2.github.io/portfolio_website/)

---

## 🛠️ Tech Stack

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![FastAPI](https://img.shields.io/badge/FastAPI-009688?style=for-the-badge&logo=fastapi&logoColor=white)
![Render](https://img.shields.io/badge/Render-46E3B7?style=for-the-badge&logo=render&logoColor=white)
![Git](https://img.shields.io/badge/Git-F05032?style=for-the-badge&logo=git&logoColor=white)

---

## 🚀 Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| `GET` | `/` | API info & health check |
| `POST` | `/json-to-xml` | Convert JSON → XML |
| `POST` | `/xml-to-json` | Convert XML → JSON |
| `POST` | `/json-to-csv` | Convert JSON → CSV |

---

## 🧪 Sample Test

**POST** `/json-to-xml` — paste this in the live demo:

```json
{
  "order": {
    "id": "ORD-001",
    "customer": "Geetha Prasanna",
    "amount": 1500,
    "status": "POSTED"
  }
}
```

---

## ▶️ Run Locally

```bash
git clone https://github.com/gsunk2/api-integration-hub.git
cd api-integration-hub
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
uvicorn app:app --reload
```

Open: http://localhost:8000/docs

---

## 💡 Why This Project?

Demonstrates enterprise data transformation logic used at
**Cognizant Technology Solutions** for **Levi Strauss & Co. (Fortune 500)** —
converting between JSON, XML and CSV formats using **DataWeave 2.0**.

The same concepts power real financial pipelines processing millions
of transactions daily. This project recreates that logic using Python and FastAPI.

---

*⭐ If you found this useful, give it a star!*
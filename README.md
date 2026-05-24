# REST API Integration Hub 🔗

A REST API that transforms data between **JSON, XML and CSV** formats.
Built with FastAPI — similar to enterprise DataWeave integrations at Cognizant.

## 👩‍💻 Author
**Geetha Prasanna Sunkara** — MuleSoft Developer & Data Scientist

## 🛠️ Tech Stack
![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![FastAPI](https://img.shields.io/badge/FastAPI-009688?style=for-the-badge&logo=fastapi&logoColor=white)

## 🚀 Endpoints
| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | / | API info |
| POST | /json-to-xml | Convert JSON to XML |
| POST | /xml-to-json | Convert XML to JSON |
| POST | /json-to-csv | Convert JSON to CSV |

## ▶️ Run Locally
pip install -r requirements.txt
uvicorn app:app --reload

Open: http://localhost:8000/docs

## 💡 Why this project?
Demonstrates enterprise data transformation logic used at
Cognizant for Levi Strauss & Co. (Fortune 500) — converting
between JSON, XML and CSV formats like DataWeave 2.0.
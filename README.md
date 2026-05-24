REST API Integration Hub 🔗
![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![FastAPI](https://img.shields.io/badge/FastAPI-009688?style=for-the-badge&logo=fastapi&logoColor=white)
![Render](https://img.shields.io/badge/Render-46E3B7?style=for-the-badge&logo=render&logoColor=white)
![GitHub](https://img.shields.io/badge/GitHub-181717?style=for-the-badge&logo=github&logoColor=white)
🌐 Live Demo
👉 Click here to try the API live!
> ⚠️ First load may take 30-50 seconds (free plan wakes up from sleep)
---
📌 About This Project
A production-ready REST API that transforms data between JSON, XML and CSV formats — built with Python and FastAPI.
This project demonstrates the same enterprise data transformation logic I used at Cognizant Technology Solutions while building MuleSoft integrations for Levi Strauss & Co. (Fortune 500) — converting financial data between JSON, XML and CSV formats using DataWeave 2.0.
---
👩‍💻 Author
Geetha Prasanna Sunkara
🎓 M.S. Data Science — University of New Haven, Connecticut
💼 MuleSoft Certified Developer (MCD Level 1)
🔗 LinkedIn
🐙 GitHub
🌐 Portfolio
📧 geethaprasanna1125@gmail.com
---
🚀 API Endpoints
Method	Endpoint	Description	Example Use
`GET`	`/`	API info & available endpoints	Health check
`POST`	`/json-to-xml`	Convert JSON → XML	Financial data processing
`POST`	`/xml-to-json`	Convert XML → JSON	Legacy system integration
`POST`	`/json-to-csv`	Convert JSON → CSV	Export to spreadsheet
---
🛠️ Tech Stack
Technology	Purpose
Python 3.13	Core programming language
FastAPI	API framework with auto Swagger docs
uvicorn	ASGI web server
dicttoxml	JSON to XML conversion
xmltodict	XML to JSON parsing
Render	Cloud deployment (free)
Git + GitHub	Version control
---
📸 API Screenshots
Swagger UI — Auto-generated docs
All endpoints are documented and testable directly from the browser at `/docs`
---
🧪 How to Test (Live)
Test JSON → XML conversion:
Go to 👉 Live API Docs
Click POST /json-to-xml
Click "Try it out"
Paste this JSON:
```json
{
  "order": {
    "id": "ORD-001",
    "customer": "Geetha Prasanna",
    "amount": 1500,
    "currency": "USD",
    "status": "POSTED"
  }
}
```
Click Execute → get XML back! ✅
Test JSON → CSV conversion:
Click POST /json-to-csv
Click "Try it out"
Paste this JSON:
```json
[
  {"name": "Geetha", "role": "MuleSoft Developer", "years": 2},
  {"name": "Alice",  "role": "Data Analyst",       "years": 3},
  {"name": "Bob",    "role": "API Engineer",        "years": 4}
]
```
Click Execute → get CSV back! ✅
---
▶️ Run Locally
Prerequisites
Python 3.10+
pip
Installation
```bash
# Clone the repo
git clone https://github.com/gsunk2/api-integration-hub.git

# Go into the folder
cd api-integration-hub

# Create virtual environment
python -m venv venv

# Activate virtual environment
# Windows:
venv\Scripts\activate
# Mac/Linux:
source venv/bin/activate

# Install packages
pip install -r requirements.txt

# Run the server
uvicorn app:app --reload
```
Open in browser
```
http://127.0.0.1:8000/docs
```
---
📁 Project Structure
```
api-integration-hub/
├── app.py              ← FastAPI routes & endpoints
├── transformer.py      ← Data conversion logic (JSON/XML/CSV)
├── requirements.txt    ← Python dependencies
├── .gitignore          ← Git ignore rules
├── postman/            ← Postman collection for testing
└── README.md           ← This file
```
---
💡 Why I Built This
At Cognizant Technology Solutions, I worked as a MuleSoft Developer for Levi Strauss & Co. — one of the world's largest fashion retailers (Fortune 500).
My main work involved:
Converting financial data between JSON ↔ XML ↔ CSV using DataWeave 2.0
Building 2,000+ lines of transformation logic for Sales Posting integrations
Ensuring zero data loss in real-time financial processing pipelines
This project recreates that same transformation logic using Python and FastAPI — showing that the same enterprise concepts can be implemented across different technologies.
---
🔗 Related Projects
Portfolio Website
GitHub Profile
---
📄 License
MIT License — feel free to use and modify!
---
⭐ If you found this useful, please give it a star! ⭐
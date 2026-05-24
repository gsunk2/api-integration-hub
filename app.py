from fastapi import FastAPI, HTTPException
from fastapi.responses import PlainTextResponse
from transformer import json_to_xml, xml_to_json, json_to_csv
from typing import Any

app = FastAPI(
    title="REST API Integration Hub",
    description="Transform data between JSON, XML and CSV",
    version="1.0.0"
)

@app.get("/")
def home():
    return {
        "message": "API Integration Hub is running!",
        "author": "Geetha Prasanna Sunkara",
        "endpoints": ["POST /json-to-xml", "POST /xml-to-json", "POST /json-to-csv"]
    }

@app.post("/json-to-xml")
def convert_json_to_xml(data: dict[str, Any]):
    try:
        result = json_to_xml(data)
        return PlainTextResponse(content=result, media_type="application/xml")
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))

@app.post("/xml-to-json")
def convert_xml_to_json(xml_body: str):
    try:
        return xml_to_json(xml_body)
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))

@app.post("/json-to-csv")
def convert_json_to_csv(data: list[dict[str, Any]]):
    try:
        result = json_to_csv(data)
        return PlainTextResponse(content=result, media_type="text/csv")
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))
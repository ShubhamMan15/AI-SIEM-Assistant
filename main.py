from fastapi import FastAPI
from pydantic import BaseModel
import os

from dotenv import load_dotenv
import google.generativeai as genai

load_dotenv()

genai.configure(
    api_key=os.getenv("GEMINI_API_KEY")
)

model = genai.GenerativeModel("gemini-3.5-flash")

app = FastAPI()


class LogRequest(BaseModel):
    log: str


@app.get("/")
def root():
    return {
        "message": "AI SIEM Assistant Running"
    }


@app.post("/analyze")
def analyze(data: LogRequest):

    prompt = f"""
You are a SOC analyst.

Analyze this security log:

{data.log}

Return:
1. Threat Type
2. Severity
3. MITRE ATT&CK Technique
4. Short Explanation
"""

    response = model.generate_content(prompt)

    return {
        "analysis": response.text
    }

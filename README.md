# AI SIEM Assistant

AI SIEM Assistant is a simple cybersecurity project that uses Google's Gemini AI model to analyze security logs and provide quick insights. The goal is to help SOC (Security Operations Center) analysts understand suspicious activities faster by automating the initial investigation process.

## What This Project Does

Instead of manually reading logs and figuring out what happened, you can send a log to this application and it will:

* Identify the possible threat type
* Estimate the severity level
* Map the activity to a MITRE ATT&CK technique
* Provide a short explanation of the event

This project demonstrates how AI can be used to assist security analysts during incident investigation and alert triage.

## How It Works

```text
Security Log
     ↓
FastAPI Application
     ↓
Google Gemini AI
     ↓
Analysis Result
```

The user sends a security log through an API request, and Gemini AI analyzes the log and returns a security assessment.

## Technologies Used

* Python
* FastAPI
* Google Gemini API
* Docker
* Uvicorn

## Project Structure

```text
AI-SIEM-Assistant/
│
├── main.py
├── requirements.txt
├── Dockerfile
└── README.md
```

## Installation

### Clone the Repository

```bash
git clone https://github.com/ShubhamMan15/AI-SIEM-Assistant.git

cd AI-SIEM-Assistant
```

### Create and Activate Virtual Environment

```bash
python3 -m venv venv

source venv/bin/activate
```

### Install Required Packages

```bash
pip install -r requirements.txt
```

### Add Gemini API Key

Create a `.env` file and add:

```env
GEMINI_API_KEY=your_api_key_here
```

## Run the Application

```bash
uvicorn main:app --reload
```

Once the server starts, open:

```text
http://127.0.0.1:8000/docs
```

Swagger UI will allow you to test the API directly from your browser.

## API Endpoints

### Check Server Status

```http
GET /
```

Response:

```json
{
  "message": "AI SIEM Assistant Running"
}
```

### Analyze a Log

```http
POST /analyze
```

Request:

```json
{
  "log": "Multiple failed SSH login attempts detected from IP 45.67.89.10"
}
```

Example Response:

```json
{
  "analysis": "Threat Type: Brute Force Attack\nSeverity: Medium\nMITRE ATT&CK Technique: T1110\nExplanation: Multiple failed login attempts may indicate a brute-force attack."
}
```

## Run with Docker

Build the image:

```bash
docker build -t ai-siem-assistant .
```

Run the container:

```bash
docker run -d -p 8000:8000 --env-file .env ai-siem-assistant
```

## Why I Built This Project

I created this project to learn how AI can be applied in cybersecurity. The project combines concepts from:

* Security Operations (SOC)
* Security log analysis
* MITRE ATT&CK framework
* API development with FastAPI
* Docker containerization
* Generative AI

It helped me understand how AI can support analysts during incident investigation and threat analysis.

## Future Improvements

Some features I would like to add in the future:

* Support for multiple log sources
* Better structured JSON responses
* Threat intelligence integration
* IOC extraction (IP addresses, domains, hashes)
* Security dashboard
* Chat-based investigation assistant

## Author

Shubham Mankar

GitHub: https://github.com/ShubhamMan15/AI-SIEM-Assistant

# Healthcare Integration Engine

A FastAPI-based backend system that processes HL7 lab messages, converts them into structured JSON, stores them in a database, and provides APIs for retrieval.

## Features

* HL7 message parsing
* REST APIs using FastAPI
* SQLite database integration
* Patient data retrieval

## Tech Stack

* Python
* FastAPI
* SQLAlchemy
* SQLite

## Run Project

```bash
uvicorn main:app --reload
```

## APIs

* **POST /parse-and-save/** → Parse HL7 and store data
* **GET /patients/{patient_id}** → Fetch patient records

## Author

Vaibhav Channe

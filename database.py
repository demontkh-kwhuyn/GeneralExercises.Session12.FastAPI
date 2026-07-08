from fastapi import FastAPI, HTTPException, status
from pydantic import BaseModel

app = FastAPI()

documents_db = {
    1: {
        "id": 1,
        "title": "Slide Python cơ bản",
        "link": "https://example.com/python-basic",
        "category": "python"
    },
    2: {
        "id": 2,
        "title": "Bài tập HTML CSS",
        "link": "https://example.com/html-css-exercise",
        "category": "frontend"
    }
}
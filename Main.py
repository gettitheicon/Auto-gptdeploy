from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

class InputData(BaseModel):
    message: str

@app.post("/generate-pdf")
def generate_pdf(data: InputData):
    return {"response": f"PDF generation triggered with: {data.message}"}

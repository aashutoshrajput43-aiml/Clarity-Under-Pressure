from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def home():
    return {"message": "Clarity Under Pressure API is working"}

@app.get("/health")
def health():
    return {"status": "healthy"}

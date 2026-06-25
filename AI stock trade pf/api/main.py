from fastapi import FastAPI
from routes import router

app = FastAPI(
    title="Fraud Detection API"
)

app.include_router(router)

@app.get("/")
def home():

    return {
        "message":
        "Fraud Detection System Running"
    }
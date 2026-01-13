from fastapi import FastAPI

app = FastAPI(title="AI RFP System")

@app.get("/")
def root():
    return {"status": "backend running"}

from fastapi import FastAPI

app = FastAPI(title= "Binocular")

@app.get("/health")
def health():
    return {"status": "ok"}
from fastapi import FastAPI

app = FastAPI()

@app.get("/api")
def health():
    return {"status": "ok"}

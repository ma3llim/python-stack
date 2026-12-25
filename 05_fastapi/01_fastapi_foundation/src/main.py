from fastapi import FastAPI

app = FastAPI()

@app.get("/health")
def health():
    return {"Message": "Server is up and running..."}
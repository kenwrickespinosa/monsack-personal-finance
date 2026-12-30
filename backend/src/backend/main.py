from fastapi import FastAPI

app = FastAPI()


@app.get("/")
def read_user():
    return {"user": "John Doe"}

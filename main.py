from fastapi import FastAPI

app = FastAPI()


@app.get("/")
def hello ():
    return "This is first API from FastAPI"


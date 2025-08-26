from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def hello() :
    return {"Message" : "Hoy es un gran día para aprender, estamos iniciando con docker"}
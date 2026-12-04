from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def mostrar_favoritos():
    return {
        "nombre": "Emily Flor de Maria Cordon Ruiz",
        "cancion_favorita": "[FREE]5202 Type Beat"
    }
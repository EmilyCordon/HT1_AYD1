from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def mostrar_favoritos():
    return {
        "nombre": "Emily Flor de Maria Cordon Ruiz",
        "album_favorito": "Aveces solo me divierto"
    }
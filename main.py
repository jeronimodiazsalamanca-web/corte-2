from fastapi import FastAPI

app=FastAPI()

@app.get('/')

def mensaje():
    return "Bienvenidos a FastAPI ingenieron de sistemas y computación" 

@app.get('/{nombre}/{codigo}')
def mensaje2(nombre:str, codigo:int):
    return f"Bienvenidos {nombre} su codigo es {codigo}"


@app.get('/uno')
def mensaje3(nombre1:str, edad:int):
    return f"hola {nombre1} su edad es {edad}"
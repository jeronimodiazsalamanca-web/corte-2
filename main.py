from fastapi import FastAPI

app= FastAPI()

productos= [
    {
        "codigo" : 1,
        "nombre" : "Esfero",
        "valor" : 3500,
        "existencias" : 10
    },
    {
        "codigo" : 2,
        "nombre" : "Cuaderno",
        "valor" : 5000,
        "existencias" : 15
    },
    {
        "codigo" : 3,
        "nombre" : "Lapiz",
        "valor" : 200,
        "existencias" : 12
    }
]

@app.get('/')

def mensaje():
    return "Bienvenidos a FastAPI ingenieron de sistemas y computación" 

@app.get('/{nombre}/{codigo}')
def mensaje2(nombre:str, codigo:int):
    return f"Bienvenidos {nombre} su codigo es {codigo}"


@app.get('/uno')
def mensaje3(nombre1:str, edad:int):
    return f"hola {nombre1} su edad es {edad}"

@app.get('/productos')
def listaproductos():
    return productos

@app.get('/productos/{cod}')
def listaproductos():
    return productos

@app.get('/productos/{cod}')
def findproductos(cod:int):
    for prod in productos:
        if prod ['codigo']==cod:
            return prod

@app.get('/productos/{nom}')
def findproducto2(nom:str):
    for prod in productos:
        if prod ['nombre']==nom:
            return prod
        
@app.post('/productos')
def createproducto(cod:int, nom:str, val:float, exi:int):
    productos.append({
        'codigo' :cod,
        'nombre' :nom,
        'valor' :val, 
        'existencias' :exi
    })
    return productos

@app.post('/productos')
def createproducto2(
    cod:int=Body(),
    nom:str=Body(),
    val:float=Body(), 
    exi:int=Body()):
    productos.append({
        'codigo ': cod,
        'nombre ': nom,
        'valor ': val,
        'existencias ': exi
    })
    return productos

@app.post('/productos')
def createProducto(cod:int, nom:str, val:float, exi: int):
    productos.append({
        'codigo ': cod,
        'nombre ': nom,
        'valor ': val,
        'existencias ': exi
    })
    return productos

@app.put('/producto/{cod}')
def updateProducto(cod:int, nom:str=Body(), val:float=Body(), exi:int=Body()):
    for prod in productos:
        if prod['codigo']==cod:
            prod['nombre']==nom
            prod['valor']==val
            prod['existencias']==exi
    return productos

@app.delete('/productos/{cod}')
def deleteproducto(cod:int):
    for prod in productos:
        if prod['codigo']==cod:
            productos.remove(prod)
    return productos
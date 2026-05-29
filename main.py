from flask import Flask
import random

app = Flask(__name__)

facts_list = ["Elon Musk afirma que las redes sociales están diseñadas para mantenernos dentro de la plataforma, de modo que pasemos el mayor tiempo posible viendo contenidos.", 
            "Según un estudio realizado en 2018, más del 50% de las personas de entre 18 y 34 años se consideran dependientes de sus smartphones.", 
            "Las redes sociales tienen aspectos positivos y negativos, y debemos ser conscientes de ambos cuando utilicemos estas plataformas.", ]

@app.route("/")
def hello_world():
    return f'''<h1>Hello, World!</h1>
    <h2>Mi primera app web </h2>
    <a href = "ruta2"> Ir a la ruta 2 </a>
    <br>
    <a href = "datos"> Ver datos </a>
    <br>
    <a href = "secret"> Página secreta </a>
    <br>
    <a href="numero">Número aleatorio</a>
    <br>
    <a href="moneda">Lanzar moneda</a>
    <br>
    <a href="adivinanza">Ver adivinanza</a>
    '''
@app.route("/ruta2")
def ruta2():
    return f'''<h1>Hello, Desde la ruta 2 </h1>
    <h2>Mi primera app web </h2>
    '''

@app.route("/datos")
def datos():
    return f'''<h1>Datos sobre la dependencia tecnologica </h1>
    <h2>Dato: {random.choice(facts_list)} </h2>
    '''

@app.route("/numero")
def numero():
    return f"<h1>Número: {random.randint(1,100)}</h1>"

@app.route("/moneda")
def moneda():
    return f"<h1>{random.choice(['Cara','Cruz'])}</h1>"

@app.route("/adivinanza")
def adivinanza():
    return f'''
    <h1>🧙 Adivinanza</h1>
    <p>Blanca por dentro, verde por fuera. Si quieres que te lo diga, espera.</p>
    '''

@app.route("/secret")
def secret():
    return f'''
    <h1>🔐 Página secreta</h1>
    <h2>Tu contraseña aleatoria es:</h2>
    <p>{random.randint(1000,9999)}ABC</p>
    '''

app.run(debug=True)
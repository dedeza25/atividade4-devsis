from flask import Flask

app = Flask(__name__)

@app.route('/')
def index():
     return "Hello, flask!"


@app.get("/versao") 
def info(): 
    versao = "1.0.0"
    return f"<h1>versao: app {versao}"


@app.get("/saudar/<usuario>") 
def bemvindo(usuario):
   return f"<h1>Bem-vindo, {usuario.capitalize()}!<h1>"
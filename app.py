from flask import Flask, redirect, render_template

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


@app.get("/quadrado/<int:n>")
def quadrado(n):
    return f"{n}² = {n ** 2}"


@app.get("/home")
def home():
    return redirect("/")


@app.get("/pagina") 
def pagina(): 
   return render_template("pagina.html")
from flask import Flask, request, render_template
import mysql.connector

app = Flask(__name__)

conexion = mysql.connector.connect(
    host="localhost",
    user="ernesto",
    password="1234",
    database="ciberseguridad"
)

@app.route("/", methods=["GET","POST"])
def login():

    if request.method == "POST":

        usuario = request.form["usuario"]
        password = request.form["password"]

        cursor = conexion.cursor()

        query = f"SELECT * FROM usuarios WHERE usuario='{usuario}' AND password='{password}'"

        print(query)

        cursor.execute(query)
        resultado = cursor.fetchall()

        if resultado:
            return "Login correcto"
        else:
            return "Usuario o contraseña incorrectos"

    return render_template("loginInyec.html")

if __name__ == "__main__":
    app.run(debug=True)
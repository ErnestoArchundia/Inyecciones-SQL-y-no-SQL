from flask import Flask, request
import mysql.connector
import json

app = Flask(__name__)

conexion = mysql.connector.connect(
    host="localhost",
    user="ernesto",
    password="1234",
    database="ciberseguridad"
)

@app.route("/nosql", methods=["GET","POST"])
def login():

    if request.method == "POST":

        usuario = request.form["usuario"]
        password = request.form["password"]

        cursor = conexion.cursor(dictionary=True)

        cursor.execute("SELECT * FROM usuarios")
        usuarios = cursor.fetchall()

        try:
            usuario_json = json.loads(usuario)
            password_json = json.loads(password)

            if "$ne" in usuario_json and "$ne" in password_json:
                return "Login correcto"

        except:
            pass

        for u in usuarios:
            if u["usuario"] == usuario and u["password"] == password:
                return "Login correcto"

        return "Usuario o contraseña incorrectos"

    return '''
<!DOCTYPE html>
<html>
<head>
<title>NoSQL Injection Login</title>

<style>

body{
    font-family: Arial, sans-serif;
    background: linear-gradient(135deg,#141e30,#243b55);
    height:100vh;
    display:flex;
    justify-content:center;
    align-items:center;
}

.login-box{
    background:white;
    padding:40px;
    border-radius:10px;
    width:300px;
    box-shadow:0 10px 25px rgba(0,0,0,0.3);
    text-align:center;
}

.login-box h2{
    margin-bottom:20px;
}

input{
    width:100%;
    padding:10px;
    margin:10px 0;
    border:1px solid #ccc;
    border-radius:5px;
}

button{
    width:100%;
    padding:10px;
    background:#243b55;
    color:white;
    border:none;
    border-radius:5px;
    cursor:pointer;
    font-size:16px;
}

button:hover{
    background:#141e30;
}

</style>

</head>

<body>

<div class="login-box">

<h2>NoSQL Injection</h2>

<form method="POST">

<input name="usuario" placeholder="Usuario">

<input type="password" name="password" placeholder="Password">

<button type="submit">Login</button>

</form>

</div>

</body>
</html>
    '''

if __name__ == "__main__":
    app.run(port=5001,debug=True)
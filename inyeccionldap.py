from flask import Flask, request
import mysql.connector

app = Flask(__name__)

conexion = mysql.connector.connect(
    host="localhost",
    user="ernesto",
    password="1234",
    database="ciberseguridad"
)

@app.route("/ldap", methods=["GET","POST"])
def login():

    if request.method == "POST":

        usuario = request.form["usuario"]
        password = request.form["password"]

        # Simulación de consulta LDAP vulnerable
        filtro = f"(&(uid={usuario})(password={password}))"

        print("Filtro LDAP:", filtro)

        cursor = conexion.cursor(dictionary=True)
        cursor.execute("SELECT * FROM usuarios")
        usuarios = cursor.fetchall()

        # Verificación normal
        for u in usuarios:
            if u["usuario"] == usuario and u["password"] == password:
                return "Login correcto"

        # Simulación de LDAP Injection
        if "*)(uid=*" in usuario or "*)(password=*" in usuario:
            return "Login correcto"

        return "Usuario o contraseña incorrectos"

    return '''
<!DOCTYPE html>
<html>
<head>
<title>LDAP Injection Login</title>

<style>

body{
    font-family: Arial, sans-serif;
    background: linear-gradient(135deg,#0f2027,#203a43,#2c5364);
    height:100vh;
    display:flex;
    justify-content:center;
    align-items:center;
}

.login-box{
    background:white;
    padding:40px;
    border-radius:12px;
    width:320px;
    box-shadow:0 15px 30px rgba(0,0,0,0.35);
    text-align:center;
}

.login-box h2{
    margin-bottom:25px;
    color:#333;
}

input{
    width:100%;
    padding:12px;
    margin:10px 0;
    border:1px solid #ccc;
    border-radius:6px;
    font-size:14px;
}

input:focus{
    border-color:#2c5364;
    outline:none;
}

button{
    width:100%;
    padding:12px;
    margin-top:10px;
    background:#2c5364;
    color:white;
    border:none;
    border-radius:6px;
    font-size:16px;
    cursor:pointer;
}

button:hover{
    background:#203a43;
}

</style>

</head>

<body>

<div class="login-box">

<h2>LDAP Injection </h2>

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
    app.run(port=5002,debug=True)
from flask import Flask, request
from lxml import etree

app = Flask(__name__)

tree = etree.parse("usuarios.xml")

@app.route("/xpath", methods=["GET","POST"])
def login():

    if request.method == "POST":

        usuario = request.form["usuario"]
        password = request.form["password"]

        # consulta XPath vulnerable
        query = f"//usuario[nombre/text()='{usuario}' and password/text()='{password}']"

        print("Consulta XPath:", query)

        resultado = tree.xpath(query)

        if resultado:
            return "Login correcto"
        else:
            return "Usuario o contraseña incorrectos"

    return '''
<!DOCTYPE html>
<html>
<head>
<title>XPath Injection Login</title>

<style>

body{
    font-family: Arial, sans-serif;
    background: linear-gradient(135deg,#232526,#414345);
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
    box-shadow:0 15px 35px rgba(0,0,0,0.4);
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
    border-color:#414345;
    outline:none;
}

button{
    width:100%;
    padding:12px;
    margin-top:10px;
    background:#414345;
    color:white;
    border:none;
    border-radius:6px;
    font-size:16px;
    cursor:pointer;
}

button:hover{
    background:#232526;
}

</style>

</head>

<body>

<div class="login-box">

<h2>XPath Injection</h2>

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
    app.run(port=5003,debug=True)
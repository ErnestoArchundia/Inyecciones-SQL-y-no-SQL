from flask import Flask, request, jsonify
import graphene
import mysql.connector

app = Flask(__name__)

# Conexión a tu base de datos
conexion = mysql.connector.connect(
    host="localhost",
    user="ernesto",
    password="1234",
    database="ciberseguridad"
)

# Modelo GraphQL
class User(graphene.ObjectType):
    id = graphene.Int()
    usuario = graphene.String()
    password = graphene.String()

# Query vulnerable
class Query(graphene.ObjectType):

    users = graphene.List(User)

    def resolve_users(root, info):

        cursor = conexion.cursor(dictionary=True)
        cursor.execute("SELECT * FROM usuarios")
        datos = cursor.fetchall()

        return datos

schema = graphene.Schema(query=Query)

@app.route("/graphql", methods=["POST"])
def graphql():

    data = request.get_json()
    result = schema.execute(data["query"])

    return jsonify(result.data)

@app.route("/")
def home():
    return """
<!DOCTYPE html>
<html>
<head>
<title>GraphQL Injection Lab</title>
</head>

<body style="font-family:Arial;text-align:center;margin-top:100px;">

<h2>GraphQL Injection Lab</h2>

<p>Usa <b>curl</b> o <b>Postman</b> para hacer consultas al endpoint:</p>

<pre>POST /graphql</pre>

<p>Ejemplo de consulta:</p>

<pre>
{
  users {
    id
    usuario
    password
  }
}
</pre>

</body>
</html>
"""

if __name__ == "__main__":
    app.run(port=5004, debug=True)
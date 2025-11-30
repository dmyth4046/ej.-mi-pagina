from flask import Flask, render_template, request

app = Flask(__name__)

@app.route("/", methods=["GET"])
def formulario():
    return render_template("formulario.html")

@app.route("/generar", methods=["POST"])
def generar():

    data = {
        "nombre": request.form["nombre"],
        "monto": request.form["monto"],
        "fecha": request.form["fecha"],
        "hora": request.form["hora"],
        "cellular": request.form["celular"],
        "operacion": request.form["operacion"]
    }

    return render_template("yape.html", data=data)

if __name__ == "__main__":
    app.run(debug=True)

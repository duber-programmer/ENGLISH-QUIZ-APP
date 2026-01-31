from flask import Flask, render_template, request, redirect, url_for, session

from logic import create_final_dict

from db import crear_usuario, validar_usuario, usuario_existe, guardar_score_usuario, get_user_scores


app = Flask(__name__)  # aqui empieza la app
app.secret_key = "clave_secreta"

@app.route("/")
def inicio():
    return redirect(
        url_for("home")
    )  # genera url automaticamente apartir del nombre de la funcion


@app.route("/home", methods=["GET", "POST"])
def home():
    error = None

    if request.method == "POST":
        usuario = request.form.get("usuario")
        contrasena = request.form.get("contrasena")

        user = validar_usuario(usuario, contrasena)

        if user:
            session["user_id"] = user["id"] # type: ignore # guarda info entre rutas
            session["usuario"] = user["usuario"] # type: ignore
            return redirect("/cuestionario")
        else:
            error = "Usuario o contraseña incorrectos"

    return render_template("home.html", error=error)



@app.route("/register", methods=["GET", "POST"])
def register():
    error = None

    if request.method == "POST":
        usuario = request.form.get("usuario")
        contrasena = request.form.get("contrasena")

        if usuario_existe(usuario):
            error = "Username already exists"
        else:
            crear_usuario(usuario, contrasena)
            return redirect("/home")

    return render_template("register.html", error=error)






@app.route("/cuestionario", methods=["GET", "POST"])
def cuestionario():
    if "user_id" not in session:
        return redirect("/home")

    paso = "clase"
    clase = None
    dificultad = None
    preguntas = None

    if request.method == "POST":
        paso = request.form.get("paso")  # controla todos los cambios

        if paso == "dificultad":
            clase = request.form.get("clase")

        elif paso == "preguntas":
            clase = request.form.get("clase")
            dificultad = request.form.get("dificultad")

            preguntas = create_final_dict(clase, dificultad)

            session["score"] = 0
            session["indice"] = 0
            session["preguntas"] = preguntas
            session["difficulty"] = dificultad
            session["score_guardado"] = False

            return redirect("/game")

    return render_template(
        "cuestionario.html",
        paso=paso,
        clase=clase,
        dificultad=dificultad,
        preguntas=preguntas
    )


@app.route("/game", methods=["GET", "POST"])
def game():
    preguntas = session.get("preguntas")
    indice = session.get("indice", 0) #si no existe dame 0

    if not preguntas:
        return redirect("/cuestionario")

    if indice >= len(preguntas):
        return redirect("/resultado")

    if request.method == "POST":
        respuesta = request.form.get("respuesta", "")
        correcta = preguntas[indice]["respuesta"]

        if respuesta.lower() == correcta.lower():
            session["score"] += 1

        session["indice"] += 1
        return redirect("/game")

    return render_template(
        "game.html",
        pregunta=preguntas[indice],
        numero=indice + 1
    )



@app.route("/resultado")
def resultado():
    if "user_id" not in session:
        return redirect("/home")

    score = session.get("score", 0)
    total = len(session.get("preguntas", []))
    difficulty = session.get("difficulty")

    if not session.get("score_guardado"):
        guardar_score_usuario(
            session["user_id"],
            score,
            total,
            difficulty
        )
        session["score_guardado"] = True

    return render_template(
        "resultado.html",
        score=score,
        total=total
    )

@app.route("/mostrar_scores")
def mostrar_scores():
    if "user_id" not in session:
        return redirect("/home")

    scores = get_user_scores(session["user_id"])
    return render_template("mostrar_scores.html", scores=scores)

app.run(debug=True)  # arranca el servidor


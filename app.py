from flask import Flask, render_template, request
import psycopg2
import os
from dotenv import load_dotenv

app = Flask(__name__)

load_dotenv()

def conectar_bd():
    return psycopg2.connect(
        host=os.getenv("DB_HOST"),
        database=os.getenv("DB_NAME"),
        user=os.getenv("DB_USER"),
        password=os.getenv("DB_PASSWORD"),
        port=os.getenv("DB_PORT")
    )

class CamposVaciosError(Exception):
    pass

class CedulaInvalidaError(Exception):
    pass

class CredencialesInvalidasError(Exception):
    pass

@app.route("/")
def inicio():
    return render_template("inicio.html")

@app.route("/login", methods=["GET", "POST"])
def login():

    if request.method == "GET":
        return render_template("login.html")

    try:
        cedula = request.form.get("cedula", "").strip()
        password = request.form.get("password", "").strip()

        if not cedula or not password:
            raise CamposVaciosError(
                "Debe completar todos los campos."
            )

        if not cedula.isdigit() or len(cedula) != 10:
            raise CedulaInvalidaError(
                "La cédula ingresada no es válida."
            )

        # Aquí posteriormente consultaremos PostgreSQL
        conexion = conectar_bd()
        cursor = conexion.cursor()

        cursor.execute("""
            SELECT
                s.nombre,
                u.password
            FROM socios s
            INNER JOIN usuarios u
                ON s.id_usuario = u.id_usuario
            WHERE s.cedula = %s
        """, (cedula,))

        usuario = cursor.fetchone()

        cursor.close()
        conexion.close()

        if usuario is None:
            raise CredencialesInvalidasError(
                "Datos incorrectos o socio no registrado."
            )

        nombre, password_bd = usuario

        if password != password_bd:
            raise CredencialesInvalidasError(
                "Datos incorrectos o socio no registrado."
            )

        return render_template(
            "login.html",
            mensaje=f"Ingreso exitoso. Bienvenido, {nombre}.",
            tipo_mensaje="exito"
        )
        

    except CamposVaciosError as e:
        return render_template(
            "login.html",
            mensaje=str(e),
            tipo_mensaje="error"
        )

    except CedulaInvalidaError as e:
        return render_template(
            "login.html",
            mensaje=str(e),
            tipo_mensaje="error"
        )

    except CredencialesInvalidasError as e:
        return render_template(
            "login.html",
            mensaje=str(e),
            tipo_mensaje="error"
        )
    
@app.route("/nosotros")
def nosotros():
    return render_template("nosotros.html")

@app.route("/noticias-eventos")
def noticias_eventos():
    return render_template("noticias_eventos.html")

@app.route("/servicios/psicologia-clinica")
def psicologia_clinica():
    return render_template("psicologia_clinica.html")


@app.route("/servicios/psicologia-educativa")
def psicologia_educativa():
    return render_template("psicologia_educativa.html")

@app.route("/capacitaciones")
def capacitaciones():
    return render_template("capacitaciones.html")


if __name__ == "__main__":
    app.run(debug=True)
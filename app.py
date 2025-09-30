from flask import Flask, render_template, request, redirect, url_for, flash
from flask_mail import Mail, Message
import os

app = Flask(__name__)
app.config['MAIL_SERVER'] = 'smtp.gmail.com'
app.config['MAIL_PORT'] = 587
app.config['MAIL_USE_TLS'] = True
app.config['MAIL_USERNAME'] = 'tu-email@gmail.com'
app.config['MAIL_PASSWORD'] = 'tu-password-o-app-password'
app.config['MAIL_DEFAULT_SENDER'] = 'tu-email@gmail.com'

mail = Mail(app)

@app.route('/')
def index():
    
    return render_template("index.html")

@app.route('/registration', methods=['GET', 'POST'])
def registration():
    if request.method == "POST":
        nombre = request.form.get("nombre")
        email = request.form.get("email")
        dni = request.form.get("dni")
        modalidad = request.form.get("modalidad")

       
        body = f"""
        Nueva inscripción recibida:

        Nombre: {nombre}
        Email: {email}
        DNI: {dni}
        Modalidad: {modalidad}
        """

        
        msg = Message(
            subject=f"Inscripción MTB - {nombre}",
            recipients=["evento.mtb@gmail.com"],  # destinatario
            body=body,
            reply_to=email
        )
        mail.send(msg)

        flash("Inscripción enviada con éxito 🎉", "success")
        return redirect(url_for("registration"))
    return render_template("registration.html")


if __name__ == '__main__':
    info_evento = {
    1: {
        "nombre": "Rally MTB 2025",
        "organizador": "Club Social y Deportivo Unidos por el Deporte",
        "descripcion": "Carrera de MTB rural en dos modalidades: 30km y 80km.",
        "fecha": "24 de Octubre de 2025",
        "horario": "8am",
        "lugar": "Tandil, Buenos Aires",
        "tipo_carrera": "MTB rural",
        "modalidad_costo": {
            1: {"nombre": "Corta", "valor": "100"},
            2: {"nombre": "Larga", "valor": "200"}
        },
        "auspiciantes": ["ausp1", "auspN"]
    }
}

    app.run("localhost", port=8081, debug=True)
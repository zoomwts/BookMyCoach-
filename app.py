#app.py

from flask import Flask, render_template, request
import json


app = Flask(__name__)

@app.route("/")
def home():
    return render_template("home.html")

@app.route("/liste-seances/")
def liste_seance():
    return render_template("liste_seances.html")

@app.route("/liste-seances/details-force/")
def details_force():
    return render_template("details_force.html")

@app.route("/liste-seances/details-brule-graisse/")
def details_brule_graisse():
    return render_template("details_brule_graisse.html")

@app.route("/liste-seances/details-detente-vertical/")
def details_detente_vertical():
    return render_template("details_detente_vertical.html")

@app.route("/admin/")
def admin():
    with open("reservations.json", "r", encoding="utf-8") as f:
        reservations=json.load(f)
    return render_template("admin.html",reservations=reservations )

@app.route("/liste-seances/reservation/", methods=["GET", "POST"])
def reservation():
    if request.method == "POST":
        nom = request.form["nom"]
        prenom = request.form["prenom"]
        email = request.form["email"]
        telephone = request.form["telephone"]
        creneau = request.form["creneau"]
        print(nom, prenom, email, telephone, creneau)  # <--- ici
        
        reservation_data = {
           "nom": nom,
           "prenom": prenom,
           "email": email,
           "telephone": telephone,
           "creneau": creneau
           }
        with open("reservations.json" , "r") as f:
            data = json.load(f)
        
        data.append(reservation_data)
        
        with open("reservations.json" , "w") as f:
            json.dump(data, f, indent=4)
        
        
        # Pour l'instant on se contente d'afficher un message simple
        return f"Merci {prenom} {nom}, votre réservation pour {creneau} a été prise en compte !"
    
    return render_template("reservation.html")

if __name__== "__main__":
    app.run(debug=True)
    
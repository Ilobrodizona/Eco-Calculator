from flask import Flask, render_template, request

app = Flask(__name__)


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/calcola", methods=["POST"])
def calcola():
    luce = float(request.form["luce"])
    auto = float(request.form["auto"])
    rifiuti = float(request.form["rifiuti"])

    co2_luce = luce * 0.4
    co2_auto = auto * 0.2
    co2_rifiuti = rifiuti * 0.5
    totale = round(co2_luce + co2_auto + co2_rifiuti, 2)

    if totale < 150:
        consiglio = "Basso: continua cosi!"
    elif totale < 350:
        consiglio = "Medio: prova a usare meno l'auto."
    else:
        consiglio = "Alto: riduci consumi e rifiuti."

    return render_template("risultato.html", totale=totale, consiglio=consiglio)


if __name__ == "__main__":
    app.run(debug=True)
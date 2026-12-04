from flask import Flask, render_template, request

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/calcola', methods=['POST'])
def calcola():
    elettricita = float(request.form.get('elettricita', 0))
    auto = float(request.form.get('auto', 0))
    rifiuti = float(request.form.get('rifiuti', 0))
    
    emissioni_elettricita = elettricita * 0.4
    emissioni_auto = auto * 0.2
    emissioni_rifiuti = rifiuti * 0.5
    
    totale = emissioni_elettricita + emissioni_auto + emissioni_rifiuti
    
    return render_template('risultato.html', totale=round(totale, 2))

if __name__ == '__main__':
    app.run(debug=True)
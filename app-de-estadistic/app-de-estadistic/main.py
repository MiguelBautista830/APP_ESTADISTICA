from flask import Flask, render_template, request, send_from_directory
import os

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/resolver-aprender')
def resolver_aprender():
    return render_template('resolver_aprender.html')

@app.route('/continuar')
def continuar():
    return render_template('continuar.html')

@app.route('/ingreso-datos')
def mostrar_datos_y_resultados():
    data = request.args.get('data')
    medidas = request.args.get('medidas')
    return render_template('datos.html', data=data, medidas=medidas)

@app.route('/practica')
def practica_page():
    return render_template('practica.html')

# Rutas para los 30 ejercicios
@app.route('/ejercicio1')
def ejercicio1():
    return render_template('ejercicio1.html')

@app.route('/ejercicio2')
def ejercicio2():
    return render_template('ejercicio2.html')

@app.route('/ejercicio3')
def ejercicio3():
    return render_template('ejercicio3.html')

@app.route('/ejercicio4')
def ejercicio4():
    return render_template('ejercicio4.html')

@app.route('/ejercicio5')
def ejercicio5():
    return render_template('ejercicio5.html')

@app.route('/ejercicio6')
def ejercicio6():
    return render_template('ejercicio6.html')

@app.route('/ejercicio7')
def ejercicio7():
    return render_template('ejercicio7.html')

@app.route('/ejercicio8')
def ejercicio8():
    return render_template('ejercicio8.html')

@app.route('/ejercicio9')
def ejercicio9():
    return render_template('ejercicio9.html')

@app.route('/ejercicio10')
def ejercicio10():
    return render_template('ejercicio10.html')

@app.route('/ejercicio11')
def ejercicio11():
    return render_template('ejercicio11.html')

@app.route('/ejercicio12')
def ejercicio12():
    return render_template('ejercicio12.html')

@app.route('/ejercicio13')
def ejercicio13():
    return render_template('ejercicio13.html')

@app.route('/ejercicio14')
def ejercicio14():
    return render_template('ejercicio14.html')

@app.route('/ejercicio15')
def ejercicio15():
    return render_template('ejercicio15.html')

@app.route('/ejercicio16')
def ejercicio16():
    return render_template('ejercicio16.html')

@app.route('/ejercicio17')
def ejercicio17():
    return render_template('ejercicio17.html')

@app.route('/ejercicio18')
def ejercicio18():
    return render_template('ejercicio18.html')

@app.route('/ejercicio19')
def ejercicio19():
    return render_template('ejercicio19.html')

@app.route('/ejercicio20')
def ejercicio20():
    return render_template('ejercicio20.html')

@app.route('/ejercicio21')
def ejercicio21():
    return render_template('ejercicio21.html')

@app.route('/ejercicio22')
def ejercicio22():
    return render_template('ejercicio22.html')

@app.route('/ejercicio23')
def ejercicio23():
    return render_template('ejercicio23.html')

@app.route('/ejercicio24')
def ejercicio24():
    return render_template('ejercicio24.html')

@app.route('/ejercicio25')
def ejercicio25():
    return render_template('ejercicio25.html')

@app.route('/ejercicio26')
def ejercicio26():
    return render_template('ejercicio26.html')

@app.route('/ejercicio27')
def ejercicio27():
    return render_template('ejercicio27.html')

@app.route('/ejercicio28')
def ejercicio28():
    return render_template('ejercicio28.html')

@app.route('/ejercicio29')
def ejercicio29():
    return render_template('ejercicio29.html')

@app.route('/ejercicio30')
def ejercicio30():
    return render_template('ejercicio30.html')

@app.route('/static/<path:filename>')
def static_files(filename):
    return send_from_directory('static', filename)

if __name__ == '__main__':
    port = int(os.environ.get('PORT', 8080))
    app.run(host='0.0.0.0', port=port, debug=True)
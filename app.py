from flask import Flask, render_template, request
import ejercicio1
import ejercicio2

app = Flask(__name__)


@app.route('/')
def index():
    return render_template('index.html')


@app.route('/ejercicio1', methods=['GET', 'POST'])
def ej1():
    datos = None
    if request.method == 'POST':
        nombre = request.form.get('nombre')
        edad = request.form.get('edad')
        cantidad = request.form.get('cantidad')

        import ejercicio1
        datos = ejercicio1.procesar(nombre, edad, cantidad)

    return render_template('ejercicio1.html', datos=datos)


@app.route('/ejercicio2', methods=['GET', 'POST'])
def ej2():
    mensaje = None
    if request.method == 'POST':
        nombre = request.form.get('nombre')
        clave = request.form.get('clave')

        import ejercicio2
        mensaje = ejercicio2.validar_usuario(nombre, clave)

    return render_template('ejercicio2.html', mensaje=mensaje)



if __name__ == '__main__':
    app.run(debug=True)

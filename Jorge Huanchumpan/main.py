from flask import Flask, render_template, request

app = Flask(__name__)

@app.route('/')
def inicio():
    return render_template('index.html')

@app.route('/ejercicio1', methods=['GET', 'POST'])
def ejercicio1():
    resultado = None
    resultado_asistencia = None
    final = None

    if request.method == 'POST':

        numero1 = float(request.form['numero1'])
        numero2 = float(request.form['numero2'])
        numero3 = float(request.form['numero3'])
        resultado = (numero1 + numero2 + numero3) / 3

        asistencia = float(request.form['asistencia'])
        resultado_asistencia = asistencia


        if asistencia >= 75 and resultado >= 40:
            final = "Curso Aprobado"
        else:
            final = "Curso Reprobado"

        return render_template(
            'ejercicio1.html',
            resultado=round(resultado, 1),
            numero1=numero1,
            numero2=numero2,
            numero3=numero3,
            resultado_asistencia=round(resultado_asistencia, 1),
            asistencia=asistencia,
            final=final
        )

    
    return render_template('ejercicio1.html')




@app.route('/ejercicio2', methods=['GET', 'POST'])
def ejercicio2():
    resultadonombre = None


    if request.method == 'POST':
        nombre1 = str(request.form['nombre1'])
        nombre2 = str(request.form['nombre2'])
        nombre3 = str(request.form['nombre3'])
        nombres = [nombre1, nombre2, nombre3]

        resultadonombre = max(nombres, key=len)



        return render_template(
            'ejercicio2.html',
            resultadonombre = resultadonombre,
            nombre1=nombre1,
            nombre2=nombre2,
            nombre3=nombre3
        )
    
    return render_template('ejercicio2.html')

if __name__ == '__main__':
    app.run(debug=True)
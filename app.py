from flask import Flask
app = Flask(__name__)

@app.route('/hobbies')
def hobbies():
    lista = ["Programar", "Jugar al fútbol", "Leer libros"]
    html = "<h1>Mis hobbies</h1><ul>"
    for hobby in lista:
        html += f"<li>{hobby}</li>"
    html += "</ul>"
    return html

if __name__ == '__main__':
    app.run(debug=True)

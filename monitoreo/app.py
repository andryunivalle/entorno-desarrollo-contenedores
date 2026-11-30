from flask import Flask, jsonify, render_template
import psutil
import platform
import socket

app = Flask(__name__)

@app.route('/')
def inicio():
    return render_template('index.html')

@app.route('/api/estado')
def estado():
    memoria = psutil.virtual_memory()
    disco = psutil.disk_usage('/')

    informacion = {
        "sistema_operativo": platform.system(),
        "nombre_equipo": socket.gethostname(),
        "cpu_porcentaje": psutil.cpu_percent(interval=1),
        "memoria": {
            "total_gb": round(memoria.total / (1024 ** 3), 2),
            "usada_gb": round(memoria.used / (1024 ** 3), 2),
            "porcentaje": memoria.percent
        },
        "disco": {
            "total_gb": round(disco.total / (1024 ** 3), 2),
            "usado_gb": round(disco.used / (1024 ** 3), 2),
            "porcentaje": disco.percent
        }
    }

    return jsonify(informacion)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)

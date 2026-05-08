from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

# Base de datos simulada
usuarios_data = [
    {"id": "USR-001", "nombre": "Carlos Mendoza", "correo": "cmendoza@empresa.com", "estado": "Activo", "departamento": "Sistemas", "rol": "Administrador TI"},
    {"id": "USR-002", "nombre": "Laura Gómez", "correo": "lgomez@empresa.com", "estado": "Activo", "departamento": "Recursos Humanos", "rol": "Usuario Estándar"},
    {"id": "USR-003", "nombre": "Roberto Silva", "correo": "rsilva@empresa.com", "estado": "Inactivo", "departamento": "Finanzas", "rol": "Auditor"},
    {"id": "USR-004", "nombre": "Ana Martínez", "correo": "amartinez@empresa.com", "estado": "Bloqueado", "departamento": "Marketing", "rol": "Usuario Estándar"},
    {"id": "USR-005", "nombre": "David Torres", "correo": "dtorres@empresa.com", "estado": "Activo", "departamento": "Sistemas", "rol": "Soporte Nivel 2"}
]

@app.route('/')
def dashboard():
    return render_template('dashboard.html', usuarios=usuarios_data)

# Ruta para Crear (Joiner)
@app.route('/agregar', methods=['POST'])
def agregar_usuario():
    nuevo_usuario = {
        "id": request.form['id_usuario'], # Tomamos el ID del formulario
        "nombre": request.form['nombre'],
        "correo": request.form['correo'],
        "estado": "Activo", # Por defecto activo
        "departamento": request.form['departamento'],
        "rol": request.form['rol']
    }
    usuarios_data.append(nuevo_usuario)
    return redirect(url_for('dashboard'))

# Ruta para Eliminar (Leaver)
@app.route('/eliminar', methods=['POST'])
def eliminar_usuarios():
    global usuarios_data
    # Obtenemos la lista de IDs seleccionados en los checkboxes
    ids_a_eliminar = request.form.getlist('usuarios_seleccionados')
    # Filtramos la lista para quedarnos solo con los que NO se van a eliminar
    usuarios_data = [u for u in usuarios_data if u['id'] not in ids_a_eliminar]
    return redirect(url_for('dashboard'))

if __name__ == '__main__':
    app.run(debug=True)
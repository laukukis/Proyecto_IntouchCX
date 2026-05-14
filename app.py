from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

# Base de datos exacta para coincidir con tus diseños
usuarios_data = [
    {"id": "USR-001", "nombre": "Carlos Mendoza", "correo": "cmendoza@empresa.com", "estado": "Activo", "departamento": "Sistemas", "rol": "Administrador TI"},
    {"id": "USR-002", "nombre": "Laura Gómez", "correo": "lgomez@empresa.com", "estado": "Activo", "departamento": "Recursos Humanos", "rol": "Usuario Estándar"},
    {"id": "USR-003", "nombre": "Roberto Silva", "correo": "rsilva@empresa.com", "estado": "Inactivo", "departamento": "Finanzas", "rol": "Auditor"},
    {"id": "USR-004", "nombre": "Ana Martínez", "correo": "amartinez@empresa.com", "estado": "Bloqueado", "departamento": "Marketing", "rol": "Usuario Estándar"},
    {"id": "USR-005", "nombre": "David Torres", "correo": "dtorres@empresa.com", "estado": "Activo", "departamento": "Sistemas", "rol": "Soporte Nivel 2"},
    {"id": "USR-006", "nombre": "Sofía Castro", "correo": "scastro@empresa.com", "estado": "Activo", "departamento": "Dirección", "rol": "Ejecutivo"},
    {"id": "USR-007", "nombre": "Javier Ruiz", "correo": "jruiz@empresa.com", "estado": "Activo", "departamento": "Ventas", "rol": "Usuario Estándar"},
    {"id": "USR-008", "nombre": "Elena Morales", "correo": "emorales@empresa.com", "estado": "Bloqueado", "departamento": "Recursos Humanos", "rol": "Gestor de Nómina"},
    {"id": "USR-009", "nombre": "Carlos Rivera", "correo": "crivera@empresa.com", "estado": "Activo", "departamento": "Sistemas", "rol": "Desarrollador Backend"}
]

@app.route('/')
def dashboard():
    search_query = request.args.get('search', '').lower()
    dept_filter = request.args.get('dept', 'Todos')

    # Filtrar por departamento
    usuarios_filtrados = usuarios_data
    if dept_filter != 'Todos':
        usuarios_filtrados = [u for u in usuarios_filtrados if u['departamento'] == dept_filter]

    # Filtrar por búsqueda
    if search_query:
        usuarios_filtrados = [
            u for u in usuarios_filtrados 
            if search_query in u['nombre'].lower() or search_query in u['id'].lower() or search_query in u['correo'].lower()
        ]

    return render_template('dashboard.html', 
                           usuarios=usuarios_filtrados, 
                           search_query=search_query, 
                           current_dept=dept_filter,
                           total_resultados=len(usuarios_filtrados))

# Funciones del Objetivo 2 (Intactas)
@app.route('/agregar', methods=['POST'])
def agregar_usuario():
    nuevo_usuario = {
        "id": request.form['id_usuario'], 
        "nombre": request.form['nombre'], 
        "correo": request.form['correo'], 
        "estado": "Activo", 
        "departamento": request.form['departamento'], 
        "rol": request.form['rol']
    }
    usuarios_data.append(nuevo_usuario)
    return redirect(url_for('dashboard'))

@app.route('/eliminar', methods=['POST'])
def eliminar_usuarios():
    global usuarios_data
    ids_a_eliminar = request.form.getlist('usuarios_seleccionados')
    usuarios_data = [u for u in usuarios_data if u['id'] not in ids_a_eliminar]
    return redirect(url_for('dashboard'))

if __name__ == '__main__':
    app.run(debug=True)
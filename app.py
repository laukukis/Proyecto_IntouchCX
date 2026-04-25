from flask import Flask, render_template

app = Flask(__name__)

# Datos simulados basados exactamente en tu diseño de Figma
usuarios_data = [
    {"id": "USR-001", "nombre": "Carlos Mendoza", "correo": "cmendoza@empresa.com", "estado": "Activo", "departamento": "Sistemas", "rol": "Administrador TI"},
    {"id": "USR-002", "nombre": "Laura Gómez", "correo": "lgomez@empresa.com", "estado": "Activo", "departamento": "Recursos Humanos", "rol": "Usuario Estándar"},
    {"id": "USR-003", "nombre": "Roberto Silva", "correo": "rsilva@empresa.com", "estado": "Inactivo", "departamento": "Finanzas", "rol": "Auditor"},
    {"id": "USR-004", "nombre": "Ana Martínez", "correo": "amartinez@empresa.com", "estado": "Bloqueado", "departamento": "Marketing", "rol": "Usuario Estándar"},
    {"id": "USR-005", "nombre": "David Torres", "correo": "dtorres@empresa.com", "estado": "Activo", "departamento": "Sistemas", "rol": "Soporte Nivel 2"},
]

@app.route('/')
def dashboard():
    return render_template('dashboard.html', usuarios=usuarios_data)

if __name__ == '__main__':
    app.run(debug=True)
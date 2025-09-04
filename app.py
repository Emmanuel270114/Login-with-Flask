from flask import Flask, render_template, request, redirect, url_for, flash, session
from flask_login import LoginManager, UserMixin, login_user, login_required, logout_user, current_user
import pyodbc

import os
from registro import registro_bp
app = Flask(__name__)
# Usa variable de entorno para la clave secreta
app.secret_key = os.environ.get('FLASK_SECRET_KEY', 'clave_insegura')
app.register_blueprint(registro_bp)

# Configuración de Flask-Login
login_manager = LoginManager()
login_manager.init_app(app)
login_manager.login_view = 'login'

# Clase de usuario para Flask-Login
class User(UserMixin):
    def __init__(self, id, username):
        self.id = id
        self.username = username

# Función para cargar usuario
@login_manager.user_loader
def load_user(user_id):
    return User(user_id, session.get('Usuario'))  # Simula carga; en producción, consulta BD

# Conexión a la BD (ajusta los parámetros según tu setup)
def get_db_connection():
    # Usa variables de entorno para credenciales
    conn_str = (
        f"DRIVER={{ODBC Driver 18 for SQL Server}};"
        # Configuración para servidor
        # f"SERVER={os.environ.get('DB_SERVER', '148.204.107.44')};"
        # f"DATABASE={os.environ.get('DB_NAME', 'SII_DII')};"
        # f"UID={os.environ.get('DB_USER', 'SAE_Admin')};"
        # f"PWD={os.environ.get('DB_PASSWORD', 'SerdIsfas43sd..')};"

        # Configuración para servidor pruebas
        f"SERVER={os.environ.get('DB_SERVER', '148.204.107.22')};"
        f"DATABASE={os.environ.get('DB_NAME', 'Base_pruebas')};"
        f"UID={os.environ.get('DB_USER', 'sa')};"
        f"PWD={os.environ.get('DB_PASSWORD', 'emmanuel280900')};"
        f"TrustServerCertificate=yes;"
    )
    conn = pyodbc.connect(conn_str)
    return conn

# Rutas de la aplicación
@app.route('/')
@login_required  # Requiere login para acceder
def index():
    conn = None
    data = []
    try:
        conn = get_db_connection()
        cursor = conn.cursor()
        # Ajusta la consulta según tu esquema de BD
        cursor.execute("SELECT * FROM [Base_pruebas].[dbo].[Cat_Alta_Usuario]")
        #cursor.execute("SELECT * FROM [SII_DII].[dbo].[prueba_Usuarios]")
        data = cursor.fetchall()
    except Exception as e:
        flash(f'Error al consultar la Base de Datos: {e}')
    finally:
        if conn:
            conn.close()
    return render_template('index.html', data=data, username=current_user.username)

# Ruta para login
@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']
        conn = None
        user_data = None
        try:
            conn = get_db_connection()
            cursor = conn.cursor()
            # Ajusta la consulta según tu esquema de BD
            cursor.execute("SELECT Id_Usuario, Usuario FROM [Base_pruebas].[dbo].[Cat_Alta_Usuario] WHERE Usuario = ? AND Contraseña = ?", (username, password))
            # cursor.execute("SELECT Id_Usuario, Usuario FROM [SII_DII].[dbo].[prueba_Usuarios] WHERE Usuario = ? AND Contraseña = ?", (username, password))
            user_data = cursor.fetchone()
        except Exception as e:
            flash(f'Error al consultar la Base de Datos: {e}')
        finally:
            if conn:
                conn.close()
        if user_data:
            user = User(user_data[0], user_data[1])
            login_user(user)
            session['username'] = username  # Consistencia en el nombre de la variable
            flash('Conexión Exitosa')
            return redirect(url_for('index'))
        else:
            flash('Usuario no encontrado. Por favor, regístrate en Cat. Alta de Usuario.')
            return redirect(url_for('registro.alta_usuario'))
    return render_template('login.html')

## Ruta para registro de usuario eliminada, ahora se usa Cat. Alta de Usuario

@app.route('/logout')
@login_required
def logout():
    logout_user()
    session.pop('username', None)
    flash('Sesión Cerrada.')
    return redirect(url_for('login'))

if __name__ == '__main__':
    app.run(debug=True)  # Ejecutar localmente en http://127.0.0.1:5000/
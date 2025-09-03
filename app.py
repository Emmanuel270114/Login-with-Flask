from flask import Flask, render_template, request, redirect, url_for, flash, session
from flask_login import LoginManager, UserMixin, login_user, login_required, logout_user, current_user
import pyodbc

import os
app = Flask(__name__)
# Usa variable de entorno para la clave secreta
app.secret_key = os.environ.get('FLASK_SECRET_KEY', 'clave_insegura')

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
    return User(user_id, session.get('NombreUsuario'))  # Simula carga; en producción, consulta BD

# Conexión a la BD (ajusta los parámetros según tu setup)
def get_db_connection():
    # Usa variables de entorno para credenciales
    conn_str = (
        f"DRIVER={{ODBC Driver 18 for SQL Server}};"
        f"SERVER={os.environ.get('DB_SERVER', '148.204.107.22')};"
        f"DATABASE={os.environ.get('DB_NAME', 'Base_pruebas')};"
        f"UID={os.environ.get('DB_USER', 'sa')};"
        f"PWD={os.environ.get('DB_PASSWORD', 'emmanuel280900')};"
        f"TrustServerCertificate=yes;"
    )
    conn = pyodbc.connect(conn_str)
    return conn

@app.route('/')
@login_required  # Requiere login para acceder
def index():
    conn = None
    data = []
    try:
        conn = get_db_connection()
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM [Base_pruebas].[dbo].[Login_Usuarios]")
        data = cursor.fetchall()
    except Exception as e:
        flash(f'Error al consultar la base de datos: {e}')
    finally:
        if conn:
            conn.close()
    return render_template('index.html', data=data, username=current_user.username)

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
            cursor.execute("SELECT id_Usuario, NombreUsuario FROM [Base_pruebas].[dbo].[Login_Usuarios] WHERE NombreUsuario = ? AND Contraseña = ?", (username, password))
            user_data = cursor.fetchone()
        except Exception as e:
            flash(f'Error al consultar la base de datos: {e}')
        finally:
            if conn:
                conn.close()
        if user_data:
            user = User(user_data[0], user_data[1])
            login_user(user)
            session['username'] = username  # Consistencia en el nombre de la variable
            flash('Conexión fue Exitosa')
            return redirect(url_for('index'))
        else:
            flash('Credenciales inválidas.')
    return render_template('login.html')

# Ruta para registro de usuario
@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']
        conn = None
        try:
            conn = get_db_connection()
            cursor = conn.cursor()
            # Verifica si el usuario ya existe
            cursor.execute("SELECT COUNT(*) FROM [Base_pruebas].[dbo].[Login_Usuarios] WHERE NombreUsuario = ?", (username,))
            exists = cursor.fetchone()[0]
            if exists:
                flash('El usuario ya existe.')
            else:
                cursor.execute("INSERT INTO [Base_pruebas].[dbo].[Login_Usuarios] (NombreUsuario, Contraseña) VALUES (?, ?)", (username, password))
                conn.commit()
                flash('Registro exitoso. Ahora puedes iniciar sesión.')
                return redirect(url_for('login'))
        except Exception as e:
            flash(f'Error al registrar: {e}')
        finally:
            if conn:
                conn.close()
    return render_template('registro.html')

@app.route('/logout')
@login_required
def logout():
    logout_user()
    session.pop('username', None)
    flash('Sesión cerrada.')
    return redirect(url_for('login'))

if __name__ == '__main__':
    app.run(debug=True)  # Ejecutar localmente en http://127.0.0.1:5000/
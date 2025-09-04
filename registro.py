## Mezclarlo con ORM

from flask import Blueprint, render_template, request, redirect, url_for, flash
from flask_login import login_required
import pyodbc
import os

registro_bp = Blueprint('registro', __name__)

# Conexión a la BD
def get_db_connection():
    conn_str = (
        f"DRIVER={{ODBC Driver 18 for SQL Server}};"
        f"SERVER={os.environ.get('DB_SERVER', '148.204.107.22')};"
        f"DATABASE={os.environ.get('DB_NAME', 'Base_pruebas')};"
        f"UID={os.environ.get('DB_USER', 'sa')};"
        f"PWD={os.environ.get('DB_PASSWORD', 'emmanuel280900')};"
        f"TrustServerCertificate=yes;"
    )
    return pyodbc.connect(conn_str)

@registro_bp.route('/alta_usuario', methods=['GET', 'POST'])
#@login_required  # Se comenta para permitir acceso sin usuario
def alta_usuario():
    unidades = []
    roles = []
    conn = None
    try:
        conn = get_db_connection()
        cursor = conn.cursor()
        cursor.execute("SELECT Nombre FROM [Base_pruebas].[dbo].[Cat_Unidad_Academica]")
        unidades = [row[0] for row in cursor.fetchall()]
        cursor.execute("SELECT Nombre FROM [Base_pruebas].[dbo].[Cat_Roles]")
        roles = [row[0] for row in cursor.fetchall()]
    except Exception as e:
        flash(f'Error al cargar catálogos: {e}')
    finally:
        if conn:
            conn.close()
    if request.method == 'POST':
            unidad_nombre = request.form['unidad']
            rol_nombre = request.form['rol']
            usuario = request.form['usuario']
            contrasena = request.form['contrasena']
            email = request.form['email']
            conn = None
            try:
                conn = get_db_connection()
                cursor = conn.cursor()
                # Buscar ID de Unidad Académica
                cursor.execute("SELECT Id_Unidad_Academica FROM [Base_pruebas].[dbo].[Cat_Unidad_Academica] WHERE Nombre = ?", (unidad_nombre,))
                unidad_row = cursor.fetchone()
                if not unidad_row:
                    flash('Unidad Académica no encontrada.')
                    return render_template('alta_usuario.html', unidades=unidades, roles=roles)
                id_unidad = unidad_row[0]
                # Buscar ID de Rol
                cursor.execute("SELECT Id_Rol FROM [Base_pruebas].[dbo].[Cat_Roles] WHERE Nombre = ?", (rol_nombre,))
                rol_row = cursor.fetchone()
                if not rol_row:
                    flash('Rol no encontrado.')
                    return render_template('alta_usuario.html', unidades=unidades, roles=roles)
                id_rol = rol_row[0]
                # Insertar usuario con IDs
                estatus = 1  # 1=Activo por defecto
                # Si en el futuro se elimina, usar estatus = 3
                cursor.execute("INSERT INTO [Base_pruebas].[dbo].[Cat_Alta_Usuario] (Id_Unidad_Academica, Id_Rol, Usuario, Contraseña, Email, Fecha_Inicio, Fecha_Modificacion, Id_Estatus) VALUES (?, ?, ?, ?, ?, GETDATE(), GETDATE(), ?)", (id_unidad, id_rol, usuario, contrasena, email, estatus))
                conn.commit()
                flash('Usuario registrado exitosamente.')
                return redirect(url_for('registro.alta_usuario'))
            except Exception as e:
                flash(f'Error al registrar usuario: {e}')
            finally:
                if conn:
                    conn.close()
    return render_template('alta_usuario.html', unidades=unidades, roles=roles)

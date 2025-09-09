# app.py
# Punto de entrada principal. Arranca la app Flask, registra blueprints

import os
from config import create_app, create_login_manager
from routes.auth import bp as auth_bp
from auth_user import User
from portada import portada_bp

app = create_app()
app.register_blueprint(portada_bp)
login_manager = create_login_manager(app)
app.register_blueprint(auth_bp)


# Registrar el user_loader después de crear login_manager
@login_manager.user_loader
def load_user(user_id):
    return User.get(user_id)

if __name__ == '__main__':
    app.run(debug=True)
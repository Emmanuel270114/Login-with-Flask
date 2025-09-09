from flask import Blueprint, render_template

portada_bp = Blueprint('portada', __name__)

@portada_bp.route('/')
def portada():
    return render_template('portada.html')

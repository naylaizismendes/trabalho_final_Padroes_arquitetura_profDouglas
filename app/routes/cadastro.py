from firebase_admin import auth
from flask import Blueprint, flash, redirect, render_template, request

cadastro_bp = Blueprint('cadastro', __name__)

@cadastro_bp.route('/cadastro', methods=['GET', 'POST'])
def cadastrar():
    if request.method == 'POST':
        email = request.form.get('email')
        password = request.form.get('senha')

        try:
            user = auth.create_user(
                email=email,
                password=password
            )
            flash('Conta criada com sucesso! Faça login.')
            return redirect('/login')

        except Exception as e:
            flash(f'Erro ao criar conta: {str(e)}')
            return redirect('/cadastro')

    # MUDADO AQUI: Volta a apontar para o seu arquivo físico atual
    return render_template('auth/signup.html')

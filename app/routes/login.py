from firebase_admin import auth
from flask import Blueprint, flash, redirect, render_template, request, session

# 1. Define o blueprint do login
login_bp = Blueprint("login", __name__)


# 2. Rota para carregar a tela e processar o login
@login_bp.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        email = request.form.get("email")
        password = request.form.get("senha")

        try:
            # Verifica se o usuário existe no Firebase
            user = auth.get_user_by_email(email)

            # Salva os dados na sessão
            session["user_id"] = user.uid
            session["user_email"] = email

            # CORRIGIDO: Redireciona diretamente para a raiz do site, evitando erros se home.index falhar
            return redirect("/")

        except Exception:
            flash("Usuário não encontrado ou erro na autenticação.")
            # CORRIGIDO: Redireciona direto para a URL /login por texto
            return redirect("/login")

    return render_template("auth/login.html")


# 3. Rota para deslogar
@login_bp.route("/logout")
def logout():
    session.clear()
    # CORRIGIDO: Redireciona direto para a URL /login por texto
    return redirect("/login")

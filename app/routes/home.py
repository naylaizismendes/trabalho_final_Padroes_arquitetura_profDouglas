import os
from datetime import datetime

from flask import (
    Blueprint,
    current_app,
    flash,
    redirect,
    render_template,
    request,
    session,
    url_for,
)
from openai import OpenAI
from werkzeug.utils import secure_filename

from app.database.firebase_config import get_db

home_bp = Blueprint("home", __name__)

ALLOWED_EXTENSIONS = {"mp3", "mp4", "wav", "m4a"}


def allowed_file(filename):
    return "." in filename and filename.rsplit(".", 1)[1].lower() in ALLOWED_EXTENSIONS


@home_bp.route("/")
def index():
    if "user_id" not in session:
        return redirect(url_for("login.login"))
    return render_template("index.html")


@home_bp.route("/upload", methods=["POST"])
def upload_file():
    if "file" not in request.files:
        flash("Nenhum arquivo enviado")
        return redirect(request.url)

    file = request.files["file"]

    if file.filename == "":
        flash("Nenhum arquivo selecionado")
        return redirect(request.url)

    if file and allowed_file(file.filename):
        filename = secure_filename(file.filename)
        filepath = os.path.join(current_app.config["UPLOAD_FOLDER"], filename)
        file.save(filepath)

        try:
            # Processar com Whisper
            client = OpenAI()
            with open(filepath, "rb") as audio_file:
                transcription = client.audio.transcriptions.create(
                    model="whisper-1",
                    file=audio_file,
                )

            # Salvar no Firestore
            db = get_db()
            user_id = session.get("user_id", "anonimo")

            doc_ref = db.collection("historico").document()
            doc_ref.set(
                {
                    "content": transcription.text,
                    "audio_filename": filename,
                    "date_created": datetime.utcnow(),
                    "user_id": user_id,
                }
            )

            flash("Transcrição concluída com sucesso!")
            return render_template("index.html", transcription=transcription.text)

        except Exception as e:
            flash(f"Erro ao processar: {str(e)}")
            return redirect(request.url)

    return redirect(request.url)

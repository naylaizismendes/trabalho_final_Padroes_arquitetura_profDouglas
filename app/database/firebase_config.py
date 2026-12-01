import os

import firebase_admin
from firebase_admin import credentials, firestore


def initialize_firebase():
    """
    Inicializa o Firebase Admin SDK.
    Certifique-se de colocar o arquivo 'serviceAccountKey.json' na raiz do projeto.
    """
    if not firebase_admin._apps:
        try:
            # Tenta carregar o arquivo de credenciais
            cred_path = os.path.join(
                os.path.dirname(os.path.dirname(os.path.dirname(__file__))),
                "serviceAccountKey.json",
            )
            if os.path.exists(cred_path):
                cred = credentials.Certificate(cred_path)
                firebase_admin.initialize_app(cred)
            else:
                print(
                    "AVISO: serviceAccountKey.json não encontrado. "
                    "Firebase não inicializado corretamente."
                )
                # Inicialização padrão (pode funcionar se estiver em ambiente GCP)
                firebase_admin.initialize_app()
        except Exception as e:
            print(f"Erro ao inicializar Firebase: {e}")


def get_db():
    return firestore.client()

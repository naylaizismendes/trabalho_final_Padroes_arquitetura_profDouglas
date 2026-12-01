"""Autentica e-mail/senha pelo Firebase Authentication REST API."""
import requests

class FirebaseAuthenticator:
    def __init__(self, api_key: str, timeout: int = 15):
        self.api_key = api_key
        self.timeout = timeout

    def authenticate(self, email: str, password: str) -> str | None:
        if not self.api_key:
            raise RuntimeError("FIREBASE_API_KEY não configurada")
        url = f"https://identitytoolkit.googleapis.com/v1/accounts:signInWithPassword?key={self.api_key}"
        response = requests.post(
            url,
            json={"email": email, "password": password, "returnSecureToken": True},
            timeout=self.timeout,
        )
        if response.status_code == 400:
            return None
        response.raise_for_status()
        return response.json().get("localId")

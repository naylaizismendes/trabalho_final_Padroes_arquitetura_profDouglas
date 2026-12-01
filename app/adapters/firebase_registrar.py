from firebase_admin import auth
from firebase_admin.exceptions import FirebaseError
from app.domain.ports import RegistrationError

class FirebaseAccountRegistrar:
    def register(self, email: str, password: str) -> None:
        try:
            auth.create_user(email=email, password=password)
        except (ValueError, FirebaseError) as error:
            raise RegistrationError(str(error)) from error

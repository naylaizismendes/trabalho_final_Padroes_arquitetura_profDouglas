from dataclasses import asdict

from app.domain.ports import Transcription


class FirestoreTranscriptionRepository:
    COLLECTION = "historico"

    def __init__(self, db):
        self._db = db

    def save(self, transcription: Transcription) -> None:
        self._db.collection(self.COLLECTION).document().set(asdict(transcription))

    def list_by_user(self, user_id: str) -> list[Transcription]:
        documents = (
            self._db.collection(self.COLLECTION)
            .where("user_id", "==", user_id)
            .order_by("date_created", direction="DESCENDING")
            .stream()
        )
        return [Transcription(**document.to_dict()) for document in documents]

from app.domain.ports import Transcription

class FirestoreTranscriptionRepository:
    def __init__(self, db):
        self.db = db

    def save(self, transcription: Transcription) -> None:
        self.db.collection("historico").add({
            "content": transcription.content,
            "audio_filename": transcription.audio_filename,
            "date_created": transcription.date_created,
            "user_id": transcription.user_id,
        })

    def list_by_user(self, user_id: str) -> list[Transcription]:
        docs = (self.db.collection("historico")
                .where("user_id", "==", user_id)
                .order_by("date_created", direction="DESCENDING")
                .stream())
        result = []
        for doc in docs:
            data = doc.to_dict()
            result.append(Transcription(
                content=data.get("content", ""),
                audio_filename=data.get("audio_filename", ""),
                date_created=data.get("date_created"),
                user_id=data.get("user_id", user_id),
            ))
        return result

class OpenAITranscriber:
    def __init__(self, client):
        self.client = client

    def transcribe(self, audio_path: str) -> str:
        with open(audio_path, "rb") as audio_file:
            result = self.client.audio.transcriptions.create(
                model="whisper-1", file=audio_file
            )
        return result.text

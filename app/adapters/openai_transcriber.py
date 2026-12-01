from openai import OpenAI


class OpenAITranscriber:
    def __init__(self, client: OpenAI, model: str = "whisper-1"):
        self._client = client
        self._model = model

    def transcribe(self, audio_path: str) -> str:
        with open(audio_path, "rb") as audio_file:
            result = self._client.audio.transcriptions.create(model=self._model, file=audio_file)
        return result.text

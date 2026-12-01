"""Contratos que o núcleo da aplicação usa, sem depender de fornecedores."""

from dataclasses import dataclass
from datetime import datetime
from typing import Protocol


@dataclass(frozen=True)
class Transcription:
    content: str
    audio_filename: str
    date_created: datetime
    user_id: str


class Transcriber(Protocol):
    def transcribe(self, audio_path: str) -> str: ...


class TranscriptionRepository(Protocol):
    def save(self, transcription: Transcription) -> None: ...

    def list_by_user(self, user_id: str) -> list[Transcription]: ...

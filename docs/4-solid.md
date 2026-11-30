# 4. Princípios SOLID

## S: Responsabilidade Única

`app/services/transcription_service.py`

```python
class TranscriptionService:
    def __init__(self, transcriber: Transcriber, repository: TranscriptionRepository):
        self._transcriber = transcriber
        self._repository = repository

    def transcribe(self, audio_path: str, filename: str, user_id: str) -> str:
        content = self._transcriber.transcribe(audio_path)
        self._repository.save(Transcription(content, filename, datetime.now(UTC), user_id))
        return content

    def history(self, user_id: str) -> list[Transcription]:
        return self._repository.list_by_user(user_id)
```

**Efeito:** Antes, `upload_file` validava o arquivo, chamava a OpenAI e gravava no Firestore. Agora a rota trata HTTP, o serviço coordena o caso de uso e cada adaptador fala com um fornecedor.

**Link permanente:** TODO

**PR:** TODO

## O: Aberto/Fechado

`app/__init__.py`

```python
def _build_service() -> TranscriptionService:
    initialize_firebase()
    return TranscriptionService(
        OpenAITranscriber(OpenAI()), FirestoreTranscriptionRepository(get_db())
    )
```

**Efeito:** Um novo motor de transcrição entra como uma nova classe e uma troca nesta montagem, sem alterar o serviço nem as rotas.

**Link permanente:** TODO

**PR:** TODO

## L: Substituição de Liskov

`tests/test_transcription_service.py`

```python
class FakeTranscriber:
    def transcribe(self, audio_path: str) -> str:
        return "texto transcrito"


class InMemoryRepository:
    def __init__(self):
        self.items = []

    def save(self, transcription):
        self.items.append(transcription)

    def list_by_user(self, user_id):
        return [item for item in self.items if item.user_id == user_id]


class TranscriptionServiceTest(unittest.TestCase):
    def test_saves_transcription_for_its_owner(self):
        service = TranscriptionService(FakeTranscriber(), InMemoryRepository())

        text = service.transcribe("audio.mp3", "audio.mp3", "user-1")

        self.assertEqual(text, "texto transcrito")
        self.assertEqual(service.history("user-1")[0].content, text)
        self.assertEqual(service.history("user-2"), [])
```

**Efeito:** `FakeTranscriber` e `InMemoryRepository` substituem OpenAI e Firestore sem mudar o serviço, o que permite testá-lo sem rede.

**Link permanente:** TODO

**PR:** TODO

## I: Segregação de Interfaces

`app/domain/ports.py`

```python
class Transcriber(Protocol):
    def transcribe(self, audio_path: str) -> str: ...


class TranscriptionRepository(Protocol):
    def save(self, transcription: Transcription) -> None: ...

    def list_by_user(self, user_id: str) -> list[Transcription]: ...
```

**Efeito:** São dois contratos pequenos: o transcritor não precisa conhecer métodos de persistência.

**Link permanente:** TODO

**PR:** TODO

## D: Inversão de Dependência

`app/adapters/openai_transcriber.py`

```python
class OpenAITranscriber:
    def __init__(self, client: OpenAI, model: str = "whisper-1"):
        self._client = client
        self._model = model

    def transcribe(self, audio_path: str) -> str:
        with open(audio_path, "rb") as audio_file:
            result = self._client.audio.transcriptions.create(model=self._model, file=audio_file)
        return result.text
```

**Efeito:** O serviço depende de `Transcriber`, não da OpenAI. Esta implementação recebe o cliente pronto, e a escolha concreta fica em `create_app`. Antes, a rota criava `OpenAI()` e chamava `get_db()`.

**Link permanente:** TODO

**PR:** TODO

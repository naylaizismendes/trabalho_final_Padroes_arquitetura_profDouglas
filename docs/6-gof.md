
---

### `docs/6-gof.md`

```markdown
# 6. Padrões GoF

Foram aplicados pelo menos três padrões com problema real neste projeto.

## 1. Adapter (estrutural)
- **Problema concreto:** a rota não deve conhecer detalhes da API OpenAI nem do client do Firestore. Esses provedores têm interfaces próprias e podem mudar.
- **Onde está:**
  - `app/adapters/openai_transcriber.py` — adapta o client OpenAI à porta `Transcriber`
  - `app/adapters/firestore_repository.py` — adapta o Firestore à porta `TranscriptionRepository`
- **Benefício:** a aplicação fala com contratos estáveis; trocar provedor muda só o adaptador.
- **Custo:** mais classes e um nível de indireção; o fluxo fica menos “linear” para quem lê pela primeira vez.

```mermaid
classDiagram
  class Transcriber {
    <<Protocol>>
    +transcribe(audio_path) str
  }
  class OpenAITranscriber {
    -client
    -model
    +transcribe(audio_path) str
  }
  class TranscriptionRepository {
    <<Protocol>>
    +save(transcription)
    +list_by_user(user_id) list
  }
  class FirestoreTranscriptionRepository {
    -db
    +save(transcription)
    +list_by_user(user_id) list
  }
  Transcriber <|.. OpenAITranscriber
  TranscriptionRepository <|.. FirestoreTranscriptionRepository

---

### `docs/4-solid.md`

```markdown
# 4. Princípios SOLID

Cada princípio abaixo aponta para o código deste repositório e para o efeito prático.

## S — Single Responsibility
**Onde:** separação entre rota de upload, adaptador de transcrição e repositório de histórico.

- A rota orquestra o fluxo HTTP (validar request, responder, flash).
- `OpenAITranscriber` só transcreve.
- `FirestoreTranscriptionRepository` só persiste/lista.

**Problema que evita:** a função `upload_file` concentrar validação, I/O de arquivo, chamada de API e persistência no mesmo bloco.

**Trecho:** `app/routes/home.py` (orquestração) + `app/adapters/openai_transcriber.py` + `app/adapters/firestore_repository.py`  
**Link permanente:** *[colar permalink do commit]*

## O — Open/Closed
**Onde:** porta `Transcriber` e implementações em `app/adapters/`.

Para usar outro provedor de transcrição no futuro, cria-se uma nova classe que implementa `Transcriber`, sem reescrever a lógica principal da rota.

**Efeito:** extensão por novo adaptador, em vez de `if provider == ...` espalhado na rota.

**Trecho:** `app/domain/ports.py` (`class Transcriber`) e `app/adapters/openai_transcriber.py`  
**Link permanente:** *[colar permalink]*

## L — Liskov Substitution
**Onde:** qualquer implementação de `Transcriber` ou `TranscriptionRepository` deve respeitar o contrato da porta.

`OpenAITranscriber.transcribe(path) -> str` e `FirestoreTranscriptionRepository.save/list_by_user` seguem as assinaturas definidas em `ports.py`. Uma implementação que quebrasse o contrato (ex.: lançar erro não tratado em todo caso de sucesso) não seria substituível.

**Efeito:** a rota pode receber qualquer objeto que cumpra o protocolo.

**Trecho:** `app/domain/ports.py`  
**Link permanente:** *[colar permalink]*

## I — Interface Segregation
**Onde:** portas pequenas e específicas.

- `Transcriber` só expõe `transcribe`.
- `TranscriptionRepository` só expõe `save` e `list_by_user`.

Ninguém é forçado a depender de métodos que não usa.

**Efeito:** adaptadores permanecem focados; testes e substituições ficam mais simples.

**Trecho:** `app/domain/ports.py`  
**Link permanente:** *[colar permalink]*

## D — Dependency Inversion
**Onde:** a camada de rotas depende das abstrações (`Transcriber`, `TranscriptionRepository`), não dos detalhes `OpenAI` e Firestore.

Os detalhes ficam nos adaptadores. A composição (quem instancia o quê) ocorre na inicialização da aplicação.

**Problema que evita:** rotas importando e acoplando diretamente `OpenAI()` e `firestore.client()` no meio do caso de uso.

**Trecho:** uso das portas na rota + implementação nos adapters  
**Link permanente:** *[colar permalink do PR que ligou os adapters]*

## Antes e depois
- **Antes:** `upload_file` criava `OpenAI()` e gravava no Firestore direto.
- **Depois:** a rota usa as portas; OpenAI e Firestore ficam atrás dos adaptadores.
- **PR da refatoração:** *[link do PR refactor-adapters]*
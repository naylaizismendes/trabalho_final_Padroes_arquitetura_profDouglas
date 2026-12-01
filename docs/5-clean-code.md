# 5. Clean Code

## Nomes claros
Exemplos no código:
- `allowed_file`, `upload_file`, `list_by_user`, `OpenAITranscriber`, `FirestoreTranscriptionRepository`.
- O nome diz a intenção sem precisar de comentário explicativo longo.

**Trecho:** `app/routes/home.py`, `app/adapters/`  
**Link permanente:** *[colar]*

## Funções pequenas e com uma responsabilidade
- Validação de extensão isolada em `allowed_file`.
- Transcrição isolada no adaptador.
- Persistência isolada no repositório.
- A rota coordena o fluxo, sem concentrar todas as regras de infraestrutura.

**Trecho:** `allowed_file` + `OpenAITranscriber.transcribe` + `FirestoreTranscriptionRepository.save`  
**Link permanente:** *[colar]*

## Poucos parâmetros e dados explícitos
O dataclass `Transcription` agrupa `content`, `audio_filename`, `date_created` e `user_id`, evitando passar vários parâmetros soltos para o repositório.

**Trecho:** `app/domain/ports.py` (`Transcription`)  
**Link permanente:** *[colar]*

## Tratamento de erro explícito
- Upload sem arquivo ou extensão inválida → flash + redirect.
- Falha na transcrição/persistência → `except` com mensagem ao usuário.
- Histórico sem sessão → redirect para login.

**Trecho:** `app/routes/home.py` e `app/routes/historico.py`  
**Link permanente:** *[colar]*

## Comentários só quando explicam o “porquê”
O código prioriza nomes e estrutura. Comentários residuais de correção pontual devem ser removidos ou substituídos por nomes/estrutura melhores.

## Linter
- Ferramenta: **ruff** (`ruff check` e `ruff format`).
- Configuração versionada: `pyproject.toml` ou `ruff.toml` na raiz.
- Comando:
  ```bash
  ruff check .
  ruff format --check .
# Dictum

Aplicação web para transcrição de áudios de audiências e depoimentos jurídicos, com histórico por usuário.

Stack principal:
- Python + Flask (Blueprints)
- Firebase Authentication + Cloud Firestore
- OpenAI Whisper API (`whisper-1`)
- Organização interna com ports & adapters

---

## O que o sistema faz

1. Cadastro e login de usuário (Firebase Auth)
2. Upload de áudio/vídeo (`.mp3`, `.mp4`, `.wav`, `.m4a`)
3. Transcrição via OpenAI Whisper
4. Persistência do resultado no Firestore
5. Consulta do histórico do usuário autenticado

---

## Pré-requisitos

- Python 3.11+ (recomendado)
- Conta OpenAI com API key
- Projeto Firebase com:
  - Authentication habilitado
  - Firestore criado
  - arquivo de credencial de conta de serviço (`serviceAccountKey.json`)

---

## Como rodar localmente

### 1. Clonar o repositório
```bash
git clone https://github.com/<SEU_USUARIO>/<SEU_REPOSITORIO>.git
cd <SEU_REPOSITORIO>

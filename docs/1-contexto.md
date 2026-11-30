# 1. Contexto

## O sistema
**Dictum** ("o que foi dito") é uma aplicação web que transcreve arquivos de áudio ou vídeo em texto e guarda o histórico das transcrições de cada usuário.

## Problema
Transcrever gravações manualmente é demorado. O sistema recebe um arquivo, obtém o texto por um serviço de transcrição e o deixa disponível para consulta.

> **A confirmar (equipe):** público-alvo e cenário de uso.

## Funcionalidades presentes no código
| Funcionalidade | Rota |
|---|---|
| Cadastro com e-mail e senha | `/cadastro` |
| Login e logout | `/login`, `/logout` |
| Envio de MP3, MP4, WAV ou M4A | `/upload` |
| Transcrição (OpenAI, modelo `whisper-1`) | `/upload` |
| Histórico do usuário | `/historico` |
| Geração de PDF pela impressão do navegador | tela inicial |

O ícone "Perfil" existe na interface, mas não tem funcionalidade.

## Sistemas externos
- **API da OpenAI:** transcrição.
- **Firebase Authentication:** contas de usuário.
- **Cloud Firestore:** armazenamento das transcrições.

## Tecnologias
Python, Flask 3.1.3, Jinja2, `openai` 1.55.3, `firebase-admin` 6.5.0 e `python-dotenv` 1.0.1.

> **TODO (evidência):** trecho de `app/__init__.py` (criação da aplicação e registro das rotas) + link permanente com hash do commit.

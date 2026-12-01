# 1. Contexto

## Problema e público-alvo
O Dictum reduz o tempo gasto por profissionais do Direito (advogados, magistrados, promotores) para transformar gravações de audiências e depoimentos em texto revisável. Em vez de ouvir o áudio várias vezes e transcrever manualmente, o usuário envia o arquivo, recebe a transcrição e consulta o histórico das transcrições já feitas.

## Escopo

### O que entra
- Aplicação web em Python com Flask, organizada em Blueprints.
- Cadastro e login de usuários com Firebase Authentication.
- Upload de áudio/vídeo nos formatos `.mp3`, `.mp4`, `.wav` e `.m4a`.
- Transcrição via API OpenAI Whisper (`whisper-1`).
- Persistência do histórico de transcrições no Firebase Cloud Firestore, vinculado ao `user_id`.
- Listagem do histórico do usuário autenticado.

### O que fica de fora
- Transcrição 100% offline/local (sem API externa).
- Diarização (separação de falantes).
- Edição colaborativa em tempo real.
- Exportação automática em `.docx` ou PDF.
- Suporte a idiomas além do português/resultado padrão da API.
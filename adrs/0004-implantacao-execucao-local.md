# ADR 0004: Implantação e execução local

## Status
Aceito

## Contexto
O trabalho será avaliado a partir do repositório e do README. O professor e o próprio grupo precisam subir a aplicação de forma previsível em máquina local, sem cluster nem pipeline complexo de produção.

## Decisão
Executar a aplicação **localmente** com:
- ambiente virtual Python;
- dependências em `requirements.txt`;
- variáveis em `.env` (ex.: `OPENAI_API_KEY`);
- credencial Firebase `serviceAccountKey.json` na raiz (fora do Git);
- entrada por `python run.py` (Flask em modo desenvolvimento).

## Alternativas consideradas
- **Docker Compose obrigatório**: descartado para não impor barreira extra de setup na correção, embora possa ser adicionado depois.
- **Deploy cloud como entrega principal** (Render/Railway/GCP): descartado como requisito mínimo; o enunciado prioriza repositório, arquitetura e código.
- **Transcrição 100% offline como premissa de deploy**: descartado na decisão atual de provedor (ver ADR 0005); manteria outro perfil de instalação (modelos locais, CPU, etc.).

## Consequências
**Positivas**
- Setup alinhado ao que a disciplina consegue avaliar rápido.
- README consegue descrever o caminho feliz de ponta a ponta.
- Segredos permanecem fora do versionamento (`.gitignore`).

**Negativas**
- Cada máquina precisa configurar chave OpenAI e Firebase.
- Modo `debug=True` não é adequado para produção real.
- Dependência de rede para Auth, Firestore e Whisper.

## Pull Request de implementação
- [colar link do PR]
# ADR 0002: Persistência de histórico e autenticação com Firebase

## Status
Aceito

## Contexto
O sistema precisa de contas de usuário e de um histórico de transcrições por usuário. Não há equipe dedicada a operar banco próprio, e o Projeto Integrador já apontava para Firebase.

## Decisão
Usar **Firebase Authentication** para contas e **Cloud Firestore** para persistir o histórico de transcrições associado ao `user_id`.

## Alternativas consideradas
- **PostgreSQL/MySQL self-hosted**: descartado pelo custo de setup, backup e operação no prazo da disciplina.
- **SQLite local apenas**: descartado porque o histórico não ficaria compartilhado entre máquinas/sessões de forma confiável e dificultaria autenticação centralizada.
- **Somente arquivos no disco**: descartado por falta de consulta estruturada por usuário e risco de inconsistência.

## Consequências
**Positivas**
- Auth e banco gerenciados, com SDK oficial em Python.
- Histórico vinculado ao usuário autenticado de forma direta.
- Menos código de infraestrutura no repositório.

**Negativas**
- Dependência de rede e do provedor Firebase.
- Modelo de dados e regras ficam acoplados ao ecossistema Google.
- Credenciais (`serviceAccountKey.json`) exigem cuidado para não versionar segredo.

## Pull Request de implementação
- [colar link do PR]
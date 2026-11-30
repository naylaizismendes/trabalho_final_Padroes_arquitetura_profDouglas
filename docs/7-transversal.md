# 7. Padrão Transversal

## Padrão Escolhido: Logging Estruturado e Tratamento Centralizado de Erros / Validações
- **Onde atua:** Cruza diferentes pontos da aplicação Flask (rotas/Blueprints, upload e validação de mídia, transcrição local com `Faster-Whisper`, persistência no Firebase Cloud Firestore e exportação em `.docx` com `python-docx`), sem pertencer a uma única tela ou regra de negócio isolada.
- **Problema resolvido:** Evita que falhas de autenticação, arquivos inválidos, erros de processamento local ou problemas de comunicação com o Firestore passem despercebidos ou exijam blocos repetidos de tratamento em cada rota.
- **Trecho de código:** `[Inserir trecho do código e link permanente com hash do commit]`
- **Efeito obtido:** Melhora a observabilidade durante o desenvolvimento e a operação, padroniza respostas de erro e facilita diagnosticar falhas ponta a ponta.
# 4. Princípios SOLID

| Princípio | Avaliação | Evidência | Melhoria proposta |
|---|---|---|---|
| **S** – Responsabilidade única | Violado em `upload_file`; atendido na separação das rotas por assunto | A função valida, salva o arquivo, transcreve, persiste e monta a resposta | Extrair serviço de transcrição e repositório |
| **O** – Aberto/fechado | Parcial | Novo assunto entra como novo Blueprint (com registro em `create_app`); trocar o transcritor exige editar a rota | Interface `Transcritor` com uma implementação por provedor |
| **L** – Substituição de Liskov | Não aplicável | O código não define hierarquias de classes próprias | Garantir o contrato ao criar implementações de `Transcritor` |
| **I** – Segregação de interfaces | Não aplicável | Não há interfaces próprias | Manter interfaces pequenas (transcrever; salvar e listar) |
| **D** – Inversão de dependência | Violado | Rotas dependem diretamente de `OpenAI`, `firebase_admin.auth` e Firestore | Injetar dependências em `create_app()` |

> As melhorias são propostas; não estão implementadas.

> **TODO (evidência):** trecho de `app/routes/home.py` (função `upload_file`: S, O e D) + link permanente com hash do commit.

> **TODO (evidência):** trecho de `app/routes/login.py` (dependência direta de `firebase_admin.auth`) + link permanente com hash do commit.

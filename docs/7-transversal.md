# 7. Preocupações transversais

| Tema | Situação atual | Proposta |
|---|---|---|
| Autenticação | Sessão Flask; **senha não verificada** | Autenticar pelo Firebase no cliente ou pela API REST e validar o ID token no servidor (`auth.verify_id_token`) |
| Autorização | Verificada só em `/` e `/historico`; histórico filtrado por `user_id` | Decorador `login_required`, incluindo `/upload` |
| Configuração e segredos | `.env` para a OpenAI; arquivo JSON para o Firebase; `SECRET_KEY` fixa | Tudo por ambiente ou cofre de segredos; `.gitignore` e `.env.example` |
| Tratamento de erros | `try/except` por rota | Tratadores centralizados e mensagens sem detalhes internos |
| Logs e observabilidade | Apenas `print` | `logging` com níveis, sem segredos nem conteúdo sensível |
| Validação | Extensão do arquivo | Limite de tamanho, tipo do conteúdo, confirmação de senha |
| Proteção web | Sem CSRF | Flask-WTF (CSRFProtect) |
| Privacidade (LGPD) | Áudio enviado à OpenAI; arquivos mantidos no disco, na pasta `static` (acessíveis por URL a quem souber o nome) | Salvar fora de `static`, apagar após transcrever, informar o usuário e permitir exclusão |
| Testes | Não há | `pytest` com serviços substituídos por dublês |

> **TODO (evidência):** trecho de `app/__init__.py` (configuração e `SECRET_KEY` (omitir o valor)) + link permanente com hash do commit.

> **TODO (evidência):** trecho de `app/routes/historico.py` (verificação de sessão e filtro por usuário) + link permanente com hash do commit.

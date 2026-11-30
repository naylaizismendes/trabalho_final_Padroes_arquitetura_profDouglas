# 2. Atributos de qualidade

> A priorização e as metas são uma **proposta** e precisam ser validadas pela equipe. Nada aqui foi medido.

| Prioridade | Atributo | Cenário e meta proposta | Situação atual no código |
|---|---|---|---|
| 1 | Segurança | Só o dono, autenticado com senha correta, acessa suas transcrições | **Não atendido** (ver abaixo) |
| 2 | Confiabilidade | Falha na OpenAI ou no Firestore gera mensagem clara, sem perder o arquivo | Parcial: há `try/except`, sem nova tentativa |
| 3 | Desempenho | O usuário recebe retorno mesmo em arquivos longos | Transcrição síncrona, dentro da requisição |
| 4 | Manutenibilidade | Trocar o serviço de transcrição sem alterar as rotas | Não atendido: chamada direta na rota |
| 5 | Testabilidade | Testar regras sem acessar serviços externos | Não há testes automatizados |

## Riscos de segurança encontrados
1. **O login não verifica a senha.** A rota consulta apenas se o e-mail existe (`auth.get_user_by_email`) e cria a sessão. Quem souber o e-mail de um usuário entra na conta dele.
2. **`SECRET_KEY` fixa no código**, o que permite forjar cookies de sessão a quem tiver o código.
3. **`run.py` imprime a chave da OpenAI** no console.
4. **`/upload` não exige login**; envios anônimos consomem a API e são gravados como `anonimo`.
5. **Modo de depuração ligado** (`debug=True`).
6. **Sem proteção CSRF** nos formulários.
7. **Confirmação de senha não validada no servidor.**
8. **Mensagens de exceção exibidas ao usuário** no cadastro e no upload.
9. **Arquivos de credenciais** (`.env`, `serviceAccountKey.json`) acompanham o pacote do projeto e não há `.gitignore`. Antes do primeiro commit, ignorá-los; como já foram compartilhados, revogar e gerar novas chaves.

## Outros riscos
- Não há limite de tamanho de upload no Flask (a API de transcrição limita o tamanho do arquivo).
- Arquivos enviados nunca são apagados, e nomes iguais se sobrescrevem.
- Em caso de erro, `/upload` redireciona para a própria URL, que só aceita POST (resulta em erro 405).
- Se a consulta do histórico falhar, a tela mostra "Nenhuma transcrição encontrada".

> **TODO (evidência):** trecho de `app/routes/login.py` (autenticação sem verificação de senha) + link permanente com hash do commit.

> **TODO (evidência):** trecho de `app/routes/home.py` (upload e tratamento de erros) + link permanente com hash do commit.

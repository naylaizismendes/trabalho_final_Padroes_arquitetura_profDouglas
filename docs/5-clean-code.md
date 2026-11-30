# 5. Clean Code

## Pontos positivos
- Arquivos pequenos, separados por assunto.
- Nomes claros em `allowed_file`, `initialize_firebase`, `get_db`, `create_app`.
- Extensões permitidas definidas em uma constante (`ALLOWED_EXTENSIONS`).
- Uso de `secure_filename` no nome do arquivo enviado.

## Pontos a melhorar
| Problema | Onde | Proposta |
|---|---|---|
| Função longa, com várias tarefas | `home.py` | Dividir em funções ou serviços |
| Arquivo aberto sem ser fechado | `home.py` | Usar `with open(...)` |
| `except Exception` genérico | rotas e `firebase_config.py` | Tratar exceções específicas |
| `print` como registro de erros e de depuração | `run.py`, `historico.py`, `firebase_config.py` | Usar `logging`; nunca registrar segredos |
| URLs fixas (`'/login'`, `'/'`) misturadas com `url_for` | rotas | Padronizar em `url_for` |
| Imports sem uso | `cadastro.py`, `login.py`, `firebase_config.py` | Remover |
| Comentários sobre correções passadas ("CORRIGIDO", "MUDADO AQUI") | `login.py`, `cadastro.py` | Remover; o histórico fica no Git |
| Idiomas misturados nos nomes | geral | Definir um padrão |
| CSS embutido e repetido; `css/style.css` referenciado mas inexistente | templates | Template base e folha de estilo única |
| Template duplicado de cadastro (`cadastro.html` não é usado) | `templates/` | Remover |
| Arquivo vazio `(Set-ExecutionPolicy` | raiz | Remover |
| Nome `requiments.txt` | raiz | Renomear para `requirements.txt` |
| README manda executar `app.py`, mas a entrada é `run.py` | `README.md` | Corrigir |

> **TODO (evidência):** trecho de `app/routes/home.py` (função longa e arquivo não fechado) + link permanente com hash do commit.

> **TODO (evidência):** trecho de `app/routes/login.py` (comentários e URLs fixas) + link permanente com hash do commit.

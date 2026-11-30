# 6. Padrões de projeto (GoF)

## Presentes no código
Nenhum padrão GoF foi implementado de forma explícita por classes próprias. Há mecanismos relacionados:

| Mecanismo | Relação | Ressalva |
|---|---|---|
| `create_app()` | Centraliza a criação do objeto da aplicação | É o idioma *Application Factory* do Flask, **não** o *Factory Method* do GoF |
| `if not firebase_admin._apps` | Garante uma única inicialização, ideia próxima do *Singleton* | Não é uma classe Singleton; usa atributo interno da biblioteca |
| `@route` | Sintaxe de decorador do Python para registrar rotas | Não é o padrão *Decorator* do GoF (não acrescenta comportamento por composição de objetos) |
| `get_db()` | Ponto único para obter o cliente do Firestore | Simplifica o acesso, mas não chega a ser uma *Facade* |

## Propostos (não implementados)
| Padrão | Aplicação | Benefício |
|---|---|---|
| **Strategy** | Provedores de transcrição intercambiáveis | Troca de provedor e testes com implementação falsa |
| **Adapter** | Isolar o SDK da OpenAI atrás da interface da aplicação | Mudanças no SDK ficam em um só lugar |
| **Facade** | Serviço que coordena salvar, transcrever e persistir | Rotas mais simples |

> **TODO (evidência):** trecho de `app/__init__.py` (`create_app`) + link permanente com hash do commit.

> **TODO (evidência):** trecho de `app/database/firebase_config.py` (inicialização única e `get_db`) + link permanente com hash do commit.

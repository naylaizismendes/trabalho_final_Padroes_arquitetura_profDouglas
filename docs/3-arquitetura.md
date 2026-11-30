# 3. Arquitetura

## Estilo
Monólito web em Flask, com páginas renderizadas no servidor e rotas separadas por Blueprints. Ver [ADR 0001](../adrs/0001-estrutura-geral.md).

## Contexto
```mermaid
flowchart LR
    U[Usuário] -->|navegador| D[Dictum - Flask]
    D -->|áudio| O[API da OpenAI]
    D -->|contas| A[Firebase Authentication]
    D -->|transcrições| F[Cloud Firestore]
    D -->|arquivos| L[(Disco local: static/uploads)]
```

## Componentes
| Componente | Responsabilidade |
|---|---|
| `run.py` | Carrega variáveis de ambiente e inicia o servidor |
| `app/__init__.py` | `create_app()`: configuração, Firebase e Blueprints |
| `app/routes/home.py` | Tela inicial, upload, transcrição e gravação |
| `app/routes/login.py` | Login e logout |
| `app/routes/cadastro.py` | Criação de conta |
| `app/routes/historico.py` | Consulta do histórico |
| `app/database/firebase_config.py` | Inicialização do Firebase e acesso ao Firestore |
| `app/templates/` | Interface (Jinja2) |
| `app/models/` | Vazio; não há modelo de domínio |

## Fluxo de transcrição
```mermaid
sequenceDiagram
    actor U as Usuário
    participant R as Rota /upload
    participant O as OpenAI
    participant F as Firestore
    U->>R: envia arquivo
    R->>R: valida extensão e salva em disco
    R->>O: transcrição (whisper-1)
    O-->>R: texto
    R->>F: grava em "historico"
    R-->>U: página com o resultado
```

## Limites da arquitetura atual
As rotas concentram entrada HTTP, regras, chamadas externas e persistência. Não há camada de serviço nem de repositório (ver [ADR 0003](../adrs/0003-organizacao-interna.md)).

> **TODO (evidência):** trecho de `app/__init__.py` (registro dos Blueprints) + link permanente com hash do commit.

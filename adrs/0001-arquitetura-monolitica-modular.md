# ADR 0001: Arquitetura monolítica modular

## Status
Aceito

## Contexto
O Dictum precisa autenticar usuários, receber áudio, transcrever e guardar histórico. O time é pequeno, o domínio ainda é contido e a entrega da disciplina exige clareza de organização interna, não distribuição em vários serviços.

## Decisão
Adotar um **monólito modular** em Python/Flask: uma única aplicação deployável, separada internamente por Blueprints (rotas) e por módulos de domínio/adaptadores.

## Alternativas consideradas
- **Microsserviços** (auth, transcrição e histórico separados): descartado pelo custo operacional e pela complexidade desproporcional ao escopo atual.
- **Serverless puro** (várias funções isoladas): descartado porque dificulta a demonstração da arquitetura interna e o fluxo local de desenvolvimento exigido na disciplina.

## Consequências
**Positivas**
- Deploy e debug simples (`python run.py`).
- Fronteiras internas ainda podem evoluir (ports/adapters) sem explodir a infraestrutura.
- Adequado ao tamanho do time e ao prazo.

**Negativas**
- Um único processo concentra falhas (se a app cai, tudo cai).
- Escalabilidade independente por parte do sistema fica limitada.

## Pull Request de implementação
- [colar link do PR]
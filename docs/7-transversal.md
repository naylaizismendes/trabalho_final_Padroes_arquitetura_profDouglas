
---

### `docs/7-transversal.md`

```markdown
# 7. Padrão transversal

## Escolhido: observabilidade básica — logs de erro + feedback ao usuário + checagem de sessão

Referência: práticas de observabilidade / resiliência de borda (tratamento explícito de falha e visibilidade do que deu errado), alinhadas ao que o livro trata em resiliência e observabilidade.

### Por que este sistema precisa
O fluxo depende de:
- sessão autenticada;
- arquivo válido;
- API OpenAI;
- Firestore.

Sem tratamento transversal mínimo, falhas ficam silenciosas ou espalhadas de forma inconsistente.

### Onde está no código
- Checagem de sessão em `home` e `historico` (redirect para login).
- Validação de upload (arquivo ausente / extensão).
- `try/except` na transcrição e na leitura do histórico, com `flash` e `print`/log do erro.
- Inicialização central do Firebase em `firebase_config.initialize_firebase`.

### Efeito
- O usuário recebe feedback legível.
- O desenvolvedor vê o erro no console/log.
- Rotas sensíveis não executam sem autenticação.

**Trecho + link permanente:** *[colar links de `home.py`, `historico.py`, `firebase_config.py`]*

### Limitação atual (honesta)
Ainda não há métricas, tracing distribuído nem health check HTTP dedicado. Para o escopo atual, o padrão transversal aplicado é o de **tratamento de falha e feedback consistente** nas bordas do monólito.
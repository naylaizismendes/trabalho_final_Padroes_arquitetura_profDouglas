# 8. Conclusão

O Dictum cumpre o fluxo principal com uma estrutura simples: monólito Flask, Blueprints e serviços gerenciados para autenticação, dados e transcrição. A solução é adequada ao porte do projeto, mas as rotas estão acopladas aos serviços externos, não há testes e há falhas de segurança que impedem o uso com dados reais.

## Próximos passos, em ordem
1. Verificar a senha no login.
2. Revogar as credenciais compartilhadas, retirar segredos do código e criar `.gitignore`.
3. Exigir login no upload, desligar `debug` e proteger contra CSRF.
4. Extrair serviço de transcrição e repositório.
5. Criar testes automatizados.
6. Definir a implantação ([ADR 0004](../adrs/0004-implantacao.md)).
7. Avaliar processamento assíncrono para arquivos longos.

## Aprendizados
> **TODO (equipe):** registrar os aprendizados e as dificuldades do grupo.

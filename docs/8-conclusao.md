# 8. Conclusão

## O que funcionou
- Separar o sistema em Blueprints tornou as rotas legíveis por assunto (login, cadastro, upload, histórico).
- Introduzir portas e adaptadores deixou explícita a dependência de OpenAI e Firestore e abriu caminho para SOLID e GoF sem discurso vazio.
- ADRs e documentação no próprio repositório facilitam a correção e a defesa do projeto.

## O que não funcionou / ficou frágil
- A documentação inicial descreveu recursos que o código ainda não tinha. Isso quebrou a Regra de Ouro até o alinhamento texto ↔ código.
- Login baseado apenas em existência de e-mail no Firebase é insuficiente para produção.
- Dependência total de rede (OpenAI + Firebase) limita uso offline e previsibilidade de custo.

## O que faríamos diferente
- Definir primeiro o que o código realmente entrega e só então documentar.
- Ligar os adaptadores desde o primeiro PR de refatoração, não deixar a rota no modelo antigo.
- Evoluir autenticação (verificação real de credenciais) e, se o produto crescer, fila assíncrona para transcrições longas.

## Referências
- Livro da disciplina de Projeto de Arquitetura de Software (PUC Campinas).
- Refactoring Guru — catálogo de padrões GoF e code smells: https://refactoring.guru
- Documentação Flask: https://flask.palletsprojects.com/
- Documentação OpenAI Audio API: https://platform.openai.com/docs/guides/speech-to-text
- Firebase Admin Python: https://firebase.google.com/docs/admin/setup
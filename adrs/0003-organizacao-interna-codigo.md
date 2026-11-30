# ADR 0003: Organização Interna em Camadas com Separação de Rotas, Serviços e Integrações

## Status
Aceito

## Contexto
No Dictum, rotas HTTP em Flask, processamento local de áudio com Faster-Whisper, persistência no Firebase Cloud Firestore e exportação de documentos `.docx` com `python-docx` tendem a ficar misturados quando tudo fica no mesmo arquivo ou função. Separar claramente essas responsabilidades facilita a manutenção, o reuso e a aplicação de princípios SOLID e padrões GoF.

## Decisão
Organizar o código interno da aplicação separando camadas/módulos de apresentação (rotas/Blueprints e templates/estáticos), serviços de aplicação/domínio (transcrição, edição, exportação `.docx`, histórico) e adaptadores de infraestrutura (cliente Firebase e motor Faster-Whisper).

## Alternativas Consideradas
- **Script único / Rotas acopladas diretamente ao modelo e ao banco:** Descartado porque dificulta isolar falhas, testar ou alterar a formatação do `.docx` e o acesso a dados sem mexer nas rotas HTTP.
- **Arquitetura de microsserviços independentes por funcionalidade:** Descartado por adicionar complexidade de rede e implantação desnecessária para o escopo atual do projeto.

## Consequências
- **Positivas:** Maior coesão e menor acoplamento entre camadas, facilitando refatorações e a rastreabilidade de mudanças por Pull Request.
- **Negativas:** Exige mais arquivos e encaminhamento entre camadas para fluxos simples, aumentando um pouco a navegação inicial entre pastas.

## Pull Request de Implementação
- [Aguardando link do PR]
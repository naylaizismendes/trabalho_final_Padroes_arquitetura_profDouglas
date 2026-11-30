# ADR 0001: Adoção de Arquitetura Monolítica Modular com Flask Blueprints

## Status
Aceito

## Contexto
O sistema Dictum tem como objetivo realizar a transcrição de audiências jurídicas localmente (via modelo Faster-Whisper em CPU), permitir a revisão humana do texto, persistir o histórico no Firebase Cloud Firestore e exportar o documento final em formato Microsoft Word (`.docx`). Como o sistema é operado em ambiente controlado e desenvolvido por uma equipe acadêmica enxuta, a solução precisa manter baixa complexidade operacional e alta coesão entre os módulos sem sobrecarga de infraestrutura distribuída.

## Decisão
Adotar uma arquitetura monolítica modular em Python utilizando o framework Flask organizado em Blueprints (separando autenticação, upload/processamento de áudio, histórico e exportação de documentos), executado em uma única unidade de implantação.

## Alternativas Consideradas
- **Microsserviços:** Descartado porque separaria transcrição, persistência e exportação em múltiplos serviços independentes, exigindo comunicação via rede, orquestração de contêineres e tratamento complexo de falhas distribuídas para um escopo que roda bem em processo único.
- **Arquitetura Serverless (FaaS):** Descartado devido às limitações de tempo de execução (timeout) e memória para carregar e executar o modelo local Faster-Whisper na CPU, além da necessidade de manter privacidade local dos arquivos de áudio sem envio para funções externas.

## Consequências
- **Positivas:** Implantação simples em um único servidor/ambiente, facilidade de depuração ponta a ponta, compartilhamento direto de configurações e menor latência interna entre upload, transcrição e geração de `.docx`.
- **Negativas:** O processamento pesado da transcrição em CPU ocorre no mesmo processo da aplicação web, exigindo controle cuidadoso de recursos para não degradar o tempo de resposta das demais rotas durante transcrições longas.

## Pull Request de Implementação
- [Aguardando link do PR]
# 2. Atributos de qualidade

Os três atributos mais importantes para este sistema (ISO/IEC 25010):

## 1. Segurança (confidentiality / authenticity)
- **Por que este:** o sistema trata gravações de processos e dados de conta. Acesso indevido ao histórico ou a contas é inaceitável.
- **Decisão de arquitetura:** autenticação com Firebase Authentication e associação de cada transcrição ao `user_id` (ADR 0002).
- **Medida observável:** rotas de upload e histórico só respondem com sessão autenticada (`user_id` na session).

## 2. Confiabilidade (fault tolerance)
- **Por que este:** falha na API de transcrição ou no Firestore não pode derrubar a aplicação inteira sem feedback.
- **Decisão de arquitetura:** tratamento de erro nas rotas de upload e histórico, com mensagem ao usuário (flash) e log do erro.
- **Medida observável:** em falha da OpenAI ou do Firestore, o usuário recebe mensagem de erro e a aplicação continua respondendo.

## 3. Manutenibilidade (modularity / modifiability)
- **Por que este:** a disciplina exige evolução com SOLID e GoF; trocar o provedor de transcrição ou o banco não deve espalhar mudanças em todas as rotas.
- **Decisão de arquitetura:** portas (`Transcriber`, `TranscriptionRepository`) e adaptadores concretos (ADR 0003).
- **Medida observável:** a rota de upload depende das portas, não de `OpenAI` nem de Firestore diretamente.

## Trade-off assumido
Priorizamos **privacidade relativa do histórico por usuário** e **simplicidade de deploy local** em troca de:
- dependência de conectividade com a API OpenAI e com o Firebase;
- latência e custo da transcrição externos (não controlamos o tempo da API).

Ou seja: ganhamos menos código de infraestrutura e autenticação pronta; perdemos independência de rede e previsibilidade de custo/tempo de transcrição.
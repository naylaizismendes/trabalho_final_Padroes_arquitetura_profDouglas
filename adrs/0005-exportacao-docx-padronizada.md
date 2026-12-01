# ADR 0005: Transcrição via API OpenAI Whisper

## Status
Aceito

## Contexto
O núcleo do Dictum é transformar áudio de audiências/depoimentos em texto. Era necessário escolher um mecanismo de transcrição viável no prazo, com qualidade aceitável em português e integração simples com Flask.

## Decisão
Usar a **API OpenAI Whisper** (`whisper-1`) por meio do adaptador `OpenAITranscriber`, que implementa a porta `Transcriber`.

## Alternativas consideradas
- **Faster-Whisper local (modelo small em CPU)**: descartado neste momento por exigir gestão de modelo, dependências nativas e tempo de setup/hardware mais imprevisível para todos os integrantes e para a correção.
- **Outro provedor cloud de speech-to-text**: descartado para reduzir dispersão; OpenAI já atende o fluxo e tem SDK estável.
- **Transcrição manual / sem IA**: descartado porque elimina o valor principal do sistema.

## Consequências
**Positivas**
- Integração rápida (`openai` SDK).
- Qualidade de transcrição boa para o protótipo.
- Encaixa na porta `Transcriber` (pode ser trocado depois sem reescrever a rota).

**Negativas**
- Custo por uso e dependência de internet.
- Áudio sensível trafega para terceiro (política de privacidade/compliance precisam ser consideradas em produção).
- Latência e limites da API ficam fora do controle do time.

## Pull Request de implementação
- [colar link do PR] 
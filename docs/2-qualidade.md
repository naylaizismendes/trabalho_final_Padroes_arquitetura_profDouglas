# 2. Atributos de Qualidade

## Desempenho e Latência Local (Eficiência de Desempenho)
- **Decisão relacionada:** ADR 0004 (Execução local com `Faster-Whisper` modelo `small` e quantização `int8` em CPU).
- **Medida observável:** Tempo de processamento da transcrição em CPU convencional dentro da proporção máxima de 1:1 em relação à duração do áudio/vídeo original (ex.: até 5 minutos para um áudio de 5 minutos), sem dependência de GPU externa em nuvem.
- **Trade-off assumido:** Rodar a inferência localmente na CPU evita custos de infraestrutura/API externa e mantém a privacidade da mídia, mas troca a velocidade máxima de processamento de um servidor com GPU pela capacidade de processamento da máquina local.

## Segurança e Privacidade dos Dados
- **Decisão relacionada:** ADR 0002 (Firebase Cloud Firestore e autenticação por usuário) e ADR 0004 (processamento local de áudio).
- **Medida observável:** Arquivos de áudio e vídeo processados localmente sem envio a APIs terceiras de transcrição, sessões autenticadas no Flask e isolamento/acesso aos históricos vinculados ao `user_id` do usuário autenticado.
- **Trade-off assumido:** Manter o áudio localmente e o histórico/autenticação na nuvem reduz exposição de mídia bruta em serviços externos de IA, mas exige conexão com a internet para salvar alterações e consultar o histórico.

## Confiabilidade e Integridade Documental
- **Decisão relacionada:** ADR 0005 (Geração dinâmica de `.docx` com `python-docx`) e ADR 0002 (Persistência no Firestore).
- **Medida observável:** Geração de arquivos `.docx` íntegros e legíveis em editores padrão (Microsoft Word, Google Docs, LibreOffice) com formatação configurada (fonte Arial 12, texto justificado e metadados cronológicos) e salvamento consistente das revisões no banco.
- **Trade-off assumido:** Gerar o `.docx` dinamicamente em memória com formatação fixa garante padronização rápida sem acúmulo de arquivos temporários no disco, em troca de menor flexibilidade de layout livre na exportação.
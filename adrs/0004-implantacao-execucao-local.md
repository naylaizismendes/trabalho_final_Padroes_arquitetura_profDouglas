# ADR 0004: Execução Local da Transcrição com Faster-Whisper e Persistência em Nuvem

## Status
Aceito

## Contexto
O Dictum processa gravações de audiências jurídicas sensíveis e precisa operar sem depender de APIs pagas de transcrição em nuvem ou GPUs externas dedicadas, mantendo ao mesmo tempo a autenticação de utilizadores e o histórico de transcrições acessíveis na nuvem.

## Decisão
Executar a inferência de fala para texto localmente em CPU utilizando o modelo `small` do Faster-Whisper com quantização `int8` no ambiente da aplicação Flask, mantendo a autenticação e o armazenamento do histórico no Firebase.

## Alternativas Consideradas
- **Transcrição em GPU na nuvem ou API externa paga:** Descartado por aumentar custos operacionais, exigir infraestrutura externa e enviar áudios de processos judiciais para serviços de terceiros.
- **Execução totalmente offline sem base em nuvem:** Descartado porque dificultaria a consulta centralizada do histórico e a gestão de contas de utilizador fora da máquina local.

## Consequências
- **Positivas:** Maior privacidade dos ficheiros de áudio processados localmente, sem custo de API de transcrição e funcionamento em hardware convencional.
- **Negativas:** O tempo de transcrição depende da CPU local e a sincronização do histórico continua a exigir conectividade com o Firebase.

## Pull Request de Implementação
- [Aguardando link do PR]
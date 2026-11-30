# 5. Clean Code

## Nomes Significativos e Intenção Clara
- **Prática:** Usar nomes descritivos para variáveis, funções, rotas e módulos relacionados a upload, transcrição, histórico e exportação `.docx`, evitando abreviações ambíguas.
- **Trecho de código:** `[Inserir trecho do código e link permanente com hash do commit]`
- **Efeito obtido:** Facilita a leitura do fluxo de dados sem depender de comentários excessivos para explicar o propósito de cada elemento.

## Funções Curtas, Coesas e com Nível Consistente de Abstração
- **Prática:** Dividir operações em funções focadas (por exemplo, validar/higienizar arquivo, executar transcrição, salvar no Firestore e gerar o `.docx`) em vez de blocos longos que misturam múltiplas etapas.
- **Trecho de código:** `[Inserir trecho do código e link permanente com hash do commit]`
- **Efeito obtido:** Melhora a testabilidade, a manutenção e a compreensão rápida de cada etapa.

## Tratamento Explícito de Erros, Limites e Entradas
- **Prática:** Validar formatos de mídia suportados, higienizar nomes de arquivos (`secure_filename`), checar autenticação/sessão e lidar com falhas de processamento ou persistência de forma previsível.
- **Trecho de código:** `[Inserir trecho do código e link permanente com hash do commit]`
- **Efeito obtido:** Evita falhas silenciosas ou comportamentos inesperados diante de arquivos inválidos, sessões expiradas ou erros externos.

## Ausência de Código Morto, Duplicação e Regras Mágicas
- **Prática:** Centralizar configurações/constantes (como extensões permitidas, modelo `Faster-Whisper` e parâmetros de formatação do `.docx`) e remover trechos não utilizados ou repetidos.
- **Trecho de código:** `[Inserir trecho do código e link permanente com hash do commit]`
- **Efeito obtido:** Reduz inconsistências quando um parâmetro muda e mantém o repositório limpo e alinhado ao `ruff`.
# 3. Arquitetura

## Visão Geral
O Dictum segue uma arquitetura monolítica modular em Python com Flask organizada por responsabilidades (Blueprints e camadas de serviço/integração), combinando processamento local de áudio em CPU com serviços em nuvem para autenticação e armazenamento de histórico.

## Componentes Principais
- **Camada Web / Apresentação (Flask, Blueprints e HTML5/CSS3/JS):** Recebe requisições HTTP, controla sessões de usuário e renderiza as telas de login/cadastro, upload de mídia, edição síncrona da transcrição e histórico.
- **Módulo de Upload e Validação de Mídia:** Recebe arquivos de áudio e vídeo (`.mp3`, `.mp4`, `.wav`, `.m4a`, `.ogg`, `.oga`, `opus`, `.flac`, `.aac`, `wma`, `webm`, `.mov`, `.mkv`), higieniza nomes via `secure_filename` e prepara a mídia para processamento local.
- **Motor de Transcrição Local (`Faster-Whisper`):** Executa o modelo `small` com quantização `int8` localmente em CPU, aplicando `initial_prompt` calibrado para termos e jargões do Direito do Trabalho.
- **Persistência e Autenticação (`Firebase Authentication` e `Firebase Cloud Firestore`):** Gerencia contas de usuário, associa transcrições ao `user_id` autenticado e mantém o histórico sincronizado na nuvem.
- **Módulo de Exportação (`python-docx`):** Gera dinamicamente em memória um documento `.docx` a partir do texto revisado, aplicando formatação padrão (fonte Arial 12, alinhamento justificado e metadados cronológicos).

## Fluxo de Dados
1. O usuário autentica-se na aplicação e envia um arquivo de áudio ou vídeo na tela de upload.
2. A rota Flask higieniza o arquivo e aciona o motor local `Faster-Whisper` na CPU para gerar o texto transcrito.
3. O sistema salva a transcrição no Firebase Cloud Firestore vinculada ao `user_id` do usuário e exibe o resultado no editor web.
4. O usuário revisa ou edita o texto na tela, salva as alterações no Firestore e, quando desejar, solicita o download do arquivo `.docx` gerado via `python-docx`.

## Diagramas
- Os diagramas de arquitetura/tecnologias e sequências ficam referenciados aqui e armazenados em `diagrams/` (ex.: `diagrams/arquitetura-dictum.mmd` ou `.puml`).
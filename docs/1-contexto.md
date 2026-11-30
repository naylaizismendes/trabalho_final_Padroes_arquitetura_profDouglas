# 1. Contexto

## Problema e Público-Alvo
O Dictum resolve a demora e o esforço manual na revisão de gravações de audiências jurídicas (depoimentos de testemunhas e partes/preposto) para o meio jurídico — como advogados, magistrados e promotores. Em vez de reouvir longos áudios e transcrever manualmente, o sistema converte gravações em texto estruturado com foco em jargões trabalhistas, permitindo revisão na interface web e exportação em `.docx`.

## Escopo
- **O que entra:**
  - Aplicação web em Python com Flask organizada em Blueprints.
  - Upload de ficheiros de áudio e vídeo nos formatos suportados (`.mp3`, `.mp4`, `.wav`, `.m4a`, `.ogg`, `.oga`, `opus`, `.flac`, `.aac`, `wma`, `webm`, `.mov` e `.mkv`) com higienização do nome via `secure_filename`.
  - Transcrição local em CPU com o modelo `small` do `Faster-Whisper` (quantização `int8`) e `initial_prompt` voltado ao Direito do Trabalho.
  - Persistência de utilizadores e histórico de transcrições no Firebase Cloud Firestore associado ao `user_id` autenticado.
  - Editor interativo para revisão do texto transcrito e exportação dinâmica em `.docx` via `python-docx` (fonte Arial 12, texto justificado e metadados cronológicos).
- **O que fica de fora:**
  - Processamento de mídia em GPU externa na nuvem.
  - Diarização automática (separação cronológica de locutores).
  - Edição colaborativa simultânea em tempo real no estilo Google Docs.
  - Tradução simultânea ou suporte a outros idiomas além de PT-BR.
  - Re-treinamento automático do modelo de IA a partir de correções do utilizador.
  - Mídias físicas/analógicas, streaming ao vivo ou formatos proprietários restritos.

## Mudanças em Relação ao Projeto Integrador
Este trabalho reutiliza a base do projeto Dictum do Projeto Integrador e adiciona a camada exigida pela disciplina de arquitetura justificada, princípios SOLID, práticas de Clean Code, padrões GoF, padrão transversal e rastreabilidade por Pull Requests e ADRs (a preencher com os PRs e trechos específicos aplicados neste repositório).
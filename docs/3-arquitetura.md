# 3. Arquitetura

## Estilo macro
**Monólito modular** (aplicação Flask única, organizada por módulos/Blueprints e por portas/adaptadores).

### Por que este estilo
- Time pequeno e domínio ainda contido (upload → transcrição → histórico).
- Um único processo facilita desenvolvimento e demonstração local.
- O livro indica monólito modular quando o limite de contexto ainda é claro e o custo operacional de distribuição não se justifica.

### Estilos considerados e descartados
| Estilo | Motivo do descarte |
|--------|--------------------|
| Microsserviços | Complexidade operacional desnecessária para o escopo atual (auth, transcrição e histórico no mesmo fluxo). |
| Serverless puro | Dificulta o fluxo didático de arquitetura interna e o controle local do repositório para a disciplina. |

## Organização interna
- **Apresentação:** Blueprints Flask + templates (`app/routes/`, `app/templates/`).
- **Domínio / portas:** contratos em `app/domain/ports.py` (`Transcriber`, `TranscriptionRepository`, `Transcription`).
- **Adaptadores:** implementações em `app/adapters/` (OpenAI e Firestore).
- **Infra de configuração:** `app/database/firebase_config.py` e `create_app()` em `app/__init__.py`.

Isso aproxima o código de uma organização hexagonal simples: a borda web depende de portas; detalhes de OpenAI e Firestore ficam nos adaptadores.

## Diagramas C4

### Contexto
```mermaid
C4Context
title Contexto - Dictum
Person(adv, "Profissional do Direito", "Envia áudio e consulta histórico")
System(dictum, "Dictum", "Transcreve áudio e guarda histórico")
System_Ext(openai, "OpenAI Whisper API", "Transcrição de áudio")
System_Ext(firebase, "Firebase", "Auth + Firestore")
Rel(adv, dictum, "Usa via navegador")
Rel(dictum, openai, "Envia áudio / recebe texto")
Rel(dictum, firebase, "Autentica e persiste histórico")
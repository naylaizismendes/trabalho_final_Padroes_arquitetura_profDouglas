# ADR 0003: Organização interna com ports e adapters

## Status
Aceito

## Contexto
As rotas Flask estavam acopladas diretamente à API OpenAI e ao client do Firestore. Isso dificultava aplicar SOLID, testar e trocar provedores sem reescrever o fluxo HTTP.

## Decisão
Organizar o código em:
- **rotas/Blueprints** (apresentação HTTP);
- **portas** em `app/domain/ports.py` (`Transcriber`, `TranscriptionRepository`, `Transcription`);
- **adaptadores** em `app/adapters/` (`OpenAITranscriber`, `FirestoreTranscriptionRepository`);
- **composição** na inicialização da aplicação (`create_app`).

## Alternativas consideradas
- **Manter tudo nas rotas** (script procedural): descartado por violar SRP/DIP e impedir demonstração limpa de SOLID/GoF.
- **Clean Architecture completa com muitos casos de uso e layers**: descartado por excesso de cerimônia para o tamanho atual do sistema.
- **MVC rígido com models ORM**: descartado porque a persistência principal é Firestore, não um ORM relacional.

## Consequências
**Positivas**
- Rotas orquestram; detalhes de OpenAI e Firestore ficam isolados.
- Facilita evidenciar SOLID (S, D, O, I) e padrões Adapter/Strategy.
- Troca de provedor de transcrição tende a se limitar a um novo adaptador.

**Negativas**
- Mais arquivos e indireção.
- Exige disciplina: se a rota voltar a instanciar `OpenAI()` direto, a decisão é desfeita na prática.

## Pull Request de implementação
- [colar link do PR `refactor/adapters` ou equivalente]
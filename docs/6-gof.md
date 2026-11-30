# 6. Padrões de Projeto (GoF)

## Padrão 1: Factory Method / Strategy (ex.: seleção ou construção de processadores/exportadores/adaptadores)
- **Categoria:** Criacional / Comportamental
- **Problema no Dictum:** Centralizar e isolar a criação ou escolha de componentes de processamento, persistência ou exportação sem espalhar condicionais complexas pelas rotas Flask.
- **Trecho de código:** `[Inserir trecho do código e link permanente com hash do commit]`
- **Efeito obtido:** Facilita a manutenção e a extensão do comportamento sem alterar as rotas ou camadas superiores.

## Padrão 2: Adapter / Facade (ex.: encapsulamento do Faster-Whisper, Firebase Firestore ou python-docx)
- **Categoria:** Estrutural
- **Problema no Dictum:** Isolar detalhes de bibliotecas externas (`Faster-Whisper`, `Firebase Admin / Firestore`, `python-docx`) por trás de interfaces ou fachadas simples para o restante da aplicação.
- **Trecho de código:** `[Inserir trecho do código e link permanente com hash do commit]`
- **Efeito obtido:** Reduz o acoplamento direto às APIs externas e concentra eventuais ajustes de versão ou configuração em um único ponto.

## Padrão 3: Template Method / Observer (se aplicável no fluxo de transcrição ou geração de documento)
- **Categoria:** Comportamental
- **Problema no Dictum:** Padronizar etapas recorrentes do fluxo (como preparação de dados, validação, execução e formatação/salvamento) mantendo clareza na sequência de execução.
- **Trecho de código:** `[Inserir trecho do código e link permanente com hash do commit]`
- **Efeito obtido:** Garante consistência entre execuções e torna o fluxo mais legível para a equipe.
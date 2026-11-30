# 4. Princípios SOLID

## S — Single Responsibility Principle (Princípio da Responsabilidade Única)
- **Aplicação no Dictum:** Separar responsabilidades distintas em módulos/classes próprias (ex.: rotas HTTP/Blueprints, transcrição com `Faster-Whisper`, persistência no Firebase Cloud Firestore e geração de `.docx` com `python-docx`), em vez de concentrar tudo na mesma rota ou função.
- **Trecho de código:** `[Inserir trecho do código e link permanente com hash do commit]`
- **Efeito obtido:** Facilita localizar e corrigir problemas em cada etapa do fluxo sem alterar outras partes do sistema.

## O — Open/Closed Principle (Princípio Aberto/Fechado)
- **Aplicação no Dictum:** Estruturar pontos de extensão (como formatos suportados, formatação de exportação ou estratégias/adaptadores de processamento) para permitir evoluções sem reescrever fluxos centrais já testados.
- **Trecho de código:** `[Inserir trecho do código e link permanente com hash do commit]`
- **Efeito obtido:** Reduz o risco de quebrar comportamentos existentes ao adicionar novos recursos ou ajustes.

## L — Liskov Substitution Principle (Princípio da Substituição de Liskov)
- **Aplicação no Dictum:** Garantir que implementações ou adaptadores intercambiáveis cumpram o mesmo contrato esperado pelos serviços que os consomem (por exemplo, serviços de persistência ou exportação mantendo assinaturas e retornos consistentes).
- **Trecho de código:** `[Inserir trecho do código e link permanente com hash do commit]`
- **Efeito obtido:** Permite trocar ou refatorar implementações sem surpresas em tempo de execução.

## I — Interface Segregation Principle (Princípio da Segregação de Interfaces)
- **Aplicação no Dictum:** Manter funções, módulos e interfaces enxutos e específicos para o que cada consumidor precisa, evitando dependências de métodos ou parâmetros irrelevantes.
- **Trecho de código:** `[Inserir trecho do código e link permanente com hash do commit]`
- **Efeito obtido:** Deixa o acoplamento mais baixo e o uso de cada componente mais claro.

## D — Dependency Inversion Principle (Princípio da Inversão de Dependência)
- **Aplicação no Dictum:** Fazer com que regras/serviços de aplicação dependam de abstrações ou interfaces/parâmetros injetados, em vez de instanciar diretamente detalhes concretos de infraestrutura em todos os lugares.
- **Trecho de código:** `[Inserir trecho do código e link permanente com hash do commit]`
- **Efeito obtido:** Torna o código mais modular, legível e fácil de manter.
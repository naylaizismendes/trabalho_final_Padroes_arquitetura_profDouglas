# ADR 0005: Geração Dinâmica de Documentos .docx com python-docx

## Status
Aceito

## Contexto
Após transcrever e revisar o depoimento na interface web, o profissional do direito precisa baixar um documento pronto para uso jurídico com formatação consistente (fonte Arial 12, texto justificado e metadados cronológicos) sem depender de editores externos apenas para aplicar o layout básico.

## Decisão
Gerar o ficheiro `.docx` em memória de forma dinâmica utilizando a biblioteca `python-docx` a partir do texto revisado da transcrição.

## Alternativas Consideradas
- **Exportação apenas em texto simples (`.txt`) ou copiar e colar manual:** Descartado porque não aplica automaticamente a formatação exigida nem os metadados de controlo, aumentando o trabalho manual do utilizador.
- **Geração de PDF como formato principal:** Descartado porque o documento final no fluxo do projeto foi definido em formato editável Microsoft Word (`.docx`) para eventuais ajustes finais no gabinete ou escritório.

## Consequências
- **Positivas:** Padronização visual automática na exportação e geração rápida sem criar ficheiros temporários permanentes no disco.
- **Negativas:** Acoplamento à estrutura e regras de formatação definidas na biblioteca `python-docx` e necessidade de tratar caracteres ou quebras de linha inesperadas no texto editado.

## Pull Request de Implementação
- [Aguardando link do PR]
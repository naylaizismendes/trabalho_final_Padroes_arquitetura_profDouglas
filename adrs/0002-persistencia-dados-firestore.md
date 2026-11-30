# ADR 0002: Persistência de Transcrições e Usuários no Firebase Cloud Firestore

## Status
Aceito

## Contexto
O Dictum precisa armazenar os dados de cadastro dos usuários (advogados, magistrados e promotores) e o histórico cronológico das transcrições realizadas, permitindo que o profissional revise, edite e recupere suas atas a qualquer momento de forma síncrona. Ao mesmo tempo, os arquivos de áudio originais não precisam ser mantidos em nuvem após o processamento local por questões de privacidade e custo de armazenamento.

## Decisão
Utilizar o Firebase Cloud Firestore (banco de dados NoSQL orientado a documentos) associado ao Firebase Authentication para persistir os registros de usuários e os documentos de transcrição vinculados ao `user_id` autenticado.

## Alternativas Consideradas
- **Banco de Dados Relacional (PostgreSQL/MySQL):** Descartado porque exigiria provisionamento de servidor de banco de dados, gerenciamento de migrações de esquema e configuração separada de autenticação para um modelo de dados simples centrado em documentos textuais por usuário.
- **Armazenamento Local em Arquivos JSON/SQLite:** Descartado porque impediria o acesso remoto ao histórico de transcrições a partir de diferentes dispositivos e não ofereceria regras de segurança nativas em nuvem por usuário autenticado.

## Consequências
- **Positivas:** Sincronização imediata das edições feitas no editor web, alta disponibilidade gerenciada pela nuvem e controle de acesso isolado por `user_id` via Security Rules.
- **Negativas:** Dependência de conexão com a internet para salvar alterações e consultar o histórico, além de limitação para consultas relacionais complexas.

## Pull Request de Implementação
- [Aguardando link do PR]
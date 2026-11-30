Dictum

Aplicação web em Flask que transcreve áudios de audiências jurídicas e guarda o histórico de cada usuário.

Transcrição pela API da OpenAI (whisper-1). O áudio é enviado a um serviço externo.
Login com Firebase Authentication e histórico no Cloud Firestore.
Formatos aceitos: mp3, mp4, wav e m4a.
Integrantes
Nome	RA
Beatriz Marinello de Almeida	24000134
Bianca Vitória da Silva	24788820
Miquéias Berne da Silva	24014654
Nayla izis Mendes Ferreira	25007828
Vitor Hugo Cruz Costa	24014950
Pré-requisitos
Git e Python 3.12
Chave da API da OpenAI
Projeto no Firebase com Authentication (e-mail/senha) e Cloud Firestore ativados
Instalação
powershell
git clone https://github.com/naylaizismendes/trabalho_final_Padroes_arquitetura_profDouglas.git
cd trabalho_final_Padroes_arquitetura_profDouglas
python -m venv venv
venv\Scripts\activate
pip install -r requiments.txt

No Linux ou macOS, ative o ambiente com source venv/bin/activate.

Configuração
No console do Firebase, gere a chave da conta de serviço e salve na raiz do projeto como serviceAccountKey.json.
Crie na raiz o arquivo .env:
OPENAI_API_KEY=sua_chave_da_openai
FIREBASE_API_KEY=chave_de_api_da_web_do_firebase
SECRET_KEY=um_texto_longo_e_aleatorio
O histórico filtra por usuário e ordena por data, o que exige um índice composto no Firestore, na coleção historico: user_id (crescente) e date_created (decrescente). Se o histórico aparecer vazio, veja no terminal o link para criar o índice.

Nunca envie .env ou serviceAccountKey.json para o GitHub.

Execução
powershell
python run.py

Acesse http://127.0.0.1:5000, crie uma conta, entre e envie um áudio. O run.py usa o modo de depuração, apenas para desenvolvimento local.

Testes e linter
powershell
python -m unittest
pip install ruff
ruff check .
ruff format --check .
Estrutura
Pasta	Responsabilidade
app/domain	Contratos e dados do domínio
app/services	Casos de uso
app/adapters	Integrações com OpenAI e Firebase
app/routes	Rotas HTTP
app/templates	Telas
app/database	Inicialização do Firebase
tests	Testes automatizados
Documentação
Contexto
Atributos de qualidade
Arquitetura
SOLID
Clean Code
Padrões GoF
Padrão transversal
Conclusão
ADRs
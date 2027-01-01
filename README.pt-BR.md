# Agent Flow

[English](README.md) · **Português (Brasil)**

Cadastre agentes LLM, conecte-os em fluxos, execute-os e acompanhe o uso de tokens. Há duas versões neste repositório:

| | **Full** (`full/`) | **Lite** (`lite/`) |
|---|---|---|
| Execução | Docker (FastAPI + Streamlit + SQLite) | Qualquer hospedagem estática, por exemplo GitHub Pages |
| Provedores | OpenAI, Anthropic, Gemini e outros, via LiteLLM | OpenAI, Anthropic e Gemini (diretamente no navegador) |
| Ferramentas (calculadora, busca na web) | Sim | Não |
| Custo em USD | Sim (preços do LiteLLM) | Não, apenas tokens |
| Memória persistente por agente + contexto compartilhado do fluxo | Sim | Não |
| Lista de modelos atualizada / entrada manual | Sim | Sim |
| Execução ao vivo, histórico e relatório de tokens | Sim | Sim |
| Armazenamento de dados | Volume SQLite no servidor | `localStorage` do navegador |
| Chaves de API | Arquivo `.env` no servidor | Informadas no navegador |

## Estrutura do repositório

```text
agent-flow/
├── README.md
├── .gitignore
├── .github/
│   └── workflows/
│       └── pages.yml          # publica lite/ no GitHub Pages
├── full/                      # versão Docker
│   ├── backend/
│   │   ├── main.py            # rotas FastAPI
│   │   ├── runner.py          # execução de agentes e fluxos, loop de ferramentas
│   │   ├── tools.py           # calculadora (AST segura), web_search
│   │   ├── models.py          # tabelas SQLAlchemy
│   │   ├── models_live.py     # listagem dinâmica de modelos por provedor
│   │   └── database.py
│   ├── frontend/
│   │   └── app.py             # interface Streamlit
│   ├── Dockerfile
│   ├── docker-compose.yml
│   ├── entrypoint.sh          # inicia API e interface no mesmo container
│   ├── requirements.txt
│   ├── .env.example
│   ├── .dockerignore
│   ├── .gitignore
│   └── README.md
└── lite/                      # versão estática
    ├── index.html             # aplicação completa (HTML + CSS + JS)
    └── README.md
```

## Início rápido

### Full (Docker)
```bash
cd full
cp .env.example .env        # adicione suas chaves de API
docker compose up --build
```
Interface: http://localhost:8501 · Documentação da API: http://localhost:8000/docs

### Lite (prévia local)
```bash
cd lite
python -m http.server 8080  # depois abra http://localhost:8080
```

## Publicar Lite no GitHub Pages
1. Envie este repositório ao GitHub (branch `master`).
2. Acesse **Settings → Pages → Source** e selecione **GitHub Actions**.
3. O workflow em `.github/workflows/pages.yml` publica a pasta `lite/` em `https://<user>.github.io/<repo>/`. Ele é executado a cada push que altera `lite/` ou manualmente pela aba **Actions**.

Somente `lite/` é publicada. A versão `full/` precisa de um servidor e nunca é exposta pelo Pages.

## Notas de segurança
- **Nunca faça commit de `.env` ou chaves de API.** O `.gitignore` já exclui `.env`.
- **Lite** mantém as chaves no navegador do usuário e chama os provedores diretamente. Use suas próprias chaves, com limite de gastos, e somente em dispositivos confiáveis. A página publicada não contém chaves.
- **Full** armazena as chaves apenas no servidor, e as portas escutam somente neste computador (`127.0.0.1`). Se publicar a aplicação, coloque autenticação na frente dela: o app não possui login.

## Testes
```bash
cd full && pip install -r requirements.txt pytest && python -m pytest tests
```
Os testes cobrem a ferramenta de calculadora e o contexto recebido por cada etapa. Eles não chamam nenhum provedor de IA.

## Limitações conhecidas
- Full: se precisar redefinir o banco após uma alteração de schema, siga o [aviso e as instruções para redefinição dos dados](full/README.pt-BR.md#redefinição-dos-dados). O comando de redefinição é destrutivo.
- Lite: a busca na web não funciona sem um servidor, devido às regras de CORS dos navegadores.

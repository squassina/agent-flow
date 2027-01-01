# Agent Flow: versão Full (Docker)

[English](README.md) · **Português (Brasil)**

Backend FastAPI + interface Streamlit + SQLite, executados em um único container. Suporte a vários provedores via LiteLLM, com ferramentas (calculadora e busca na web), visualização de execução ao vivo, histórico e relatórios de tokens e custos.

## Executar
```bash
cp .env.example .env     # OPENAI_API_KEY, ANTHROPIC_API_KEY, GEMINI_API_KEY
docker compose up --build
```
- Interface: http://localhost:8501
- Documentação da API: http://localhost:8000/docs
- Os dados ficam no volume `agent_data`. Consulte [Redefinição dos dados](#redefinição-dos-dados) antes de removê-lo.

## Redefinição dos dados

**Atenção: `docker compose down -v` exclui permanentemente os dados persistidos do Agent Flow armazenados no volume Docker `agent_data`, incluindo o histórico de execuções e o conteúdo do banco de dados. Esta operação não pode ser desfeita.**

Antes de executar:
1. Faça backup dos dados que deseja preservar.
2. Para apenas parar a aplicação, use `docker compose down` (sem `-v`), que remove os containers e preserva o volume.

Execute o comando abaixo somente se quiser apagar intencionalmente os dados persistidos:

```bash
docker compose down -v
```

Os dados de `agent_data` serão perdidos; a aplicação criará um banco novo na próxima inicialização.

## Executar sem Docker
```bash
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
cd backend && uvicorn main:app --reload          # terminal 1
cd frontend && streamlit run app.py              # terminal 2
```

## Observações
- Modelos: a aba Agents lista dinamicamente os modelos disponíveis para suas chaves (botão 🔄) e também aceita um nome de modelo digitado. Modelos Gemini precisam do prefixo `gemini/` (por exemplo, `gemini/gemini-2.5-flash`).
- `backend/runner.py` executa cada fluxo em uma tarefa em segundo plano, com sua própria sessão de banco de dados, e registra cada etapa.
- As portas escutam somente em `127.0.0.1`. Esta aplicação não tem autenticação. Não a exponha publicamente sem login ou autenticação por proxy reverso.

## Contexto e memória dos agentes
- **Modo de contexto do fluxo**
  - `chain` (padrão): cada agente recebe apenas a saída do agente anterior. É o modo de menor custo.
  - `shared`: cada agente recebe a solicitação original, um resumo curto (≈400 caracteres) das etapas anteriores e a saída completa da etapa anterior. Mantém o contexto sem reenviar tudo.
- **Memória persistente por agente** (opcional): após cada etapa, o agente consolida a interação em um resumo limitado (`memory_max_chars`, padrão 1500). Esse resumo é incluído no system prompt em execuções futuras, em qualquer fluxo, e salvo na tabela `agent_memory`. Pode ser editado ou apagado na aba Agents.
- **Memória de baixo custo** (opcional, por agente):
  - `memory_model`: modelo usado exclusivamente para consolidar a memória. **Vazio = automático**: seleciona o modelo de chat mais barato entre os disponíveis nas suas chaves (lista dinâmica) que tenha preço na tabela do LiteLLM (ponderação 3:1 entre custo de entrada e saída; ignora modelos preview, áudio, imagem, embeddings e descontinuados). `same` = mesmo modelo do agente. Ou informe um modelo específico. Sem lista dinâmica (nenhuma chave configurada), usa o modelo do agente. A escolha atual aparece na aba Agents e em `GET /models/cheapest`.
  - `memory_every` (N): as interações são acumuladas e a memória é consolidada em uma única chamada a cada N interações (em vez de uma chamada por etapa). Se a chamada falhar, o buffer é mantido para a próxima tentativa.
  - `memory_min_chars`: saídas menores que esse tamanho (padrão 200) são ignoradas, pois raramente contêm informação duradoura.
- Os custos de atualização da memória são registrados com `kind=memory` (usando o modelo selecionado) e aparecem separadamente no Report.
- Bancos de dados legados são migrados automaticamente (novas colunas adicionadas via `ALTER TABLE`).

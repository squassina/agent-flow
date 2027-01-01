# Agent Flow: versão Lite (estática)

[English](README.md) · **Português (Brasil)**

Um único arquivo `index.html`: agentes, fluxos, execuções, histórico e relatório de tokens, tudo no navegador. Os dados e as chaves de API ficam no `localStorage`; as solicitações vão diretamente para OpenAI, Anthropic e Gemini.

## Usar
- Localmente: execute `python -m http.server 8080` e abra http://localhost:8080
- No GitHub Pages: consulte o README da raiz (o workflow publica esta pasta).

## Limitações
- Não há ferramentas (calculadora, busca na web) nem custo em USD; apenas tokens.
- Os dados ficam vinculados a um único navegador (`localStorage`); não há backup nem exportação.
- As chaves ficam no navegador. Use suas próprias chaves, com limite de gastos, somente em dispositivos confiáveis.

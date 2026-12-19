# TrollgianismIA

Núcleo inicial da TrollgianismIA: motor de conversa, memória local SQLite e conexão modular com um modelo via Ollama.

> Esta versão é uma base funcional para desenvolvimento. Ela não contém modelos de IA; o Ollama precisa estar instalado em um computador/servidor compatível para gerar respostas. O Moto E13 pode editar/guardar o projeto, mas não é adequado para executar modelos grandes localmente.

## Começar

1. Extraia o ZIP inteiro. **Não crie pastas manualmente**: o ZIP já contém toda a estrutura.
2. Abra a pasta `TrollgianismIA-v0.2`.
3. Em um computador com Python 3.10+, execute:

   ```bash
   python -m venv .venv
   ```

   Linux/macOS:
   ```bash
   source .venv/bin/activate
   pip install -e ".[dev]"
   cp .env.example .env
   ```

   Windows PowerShell:
   ```powershell
   .\.venv\Scripts\Activate.ps1
   pip install -e ".[dev]"
   Copy-Item .env.example .env
   ```

4. Instale e inicie o Ollama no computador que vai hospedar o modelo. Baixe um modelo compatível com a memória disponível e ajuste `TROLLGIANISMIA_MODEL` no `.env`.
5. Rode:
   ```bash
   python -m trollgianismia
   ```

## Configuração

As variáveis podem ser definidas no ambiente ou no arquivo `.env`:

- `TROLLGIANISMIA_PROVIDER`: `ollama` (padrão)
- `TROLLGIANISMIA_OLLAMA_URL`: padrão `http://127.0.0.1:11434`
- `TROLLGIANISMIA_MODEL`: modelo configurado no Ollama
- `TROLLGIANISMIA_DB_PATH`: banco SQLite, padrão `data/memory.db`
- `TROLLGIANISMIA_SYSTEM_PROMPT`: instrução base da IA

## Testes

```bash
pytest
```

Os testes usam um provedor falso; não precisam de internet nem do Ollama.

## Estrutura

```text
TrollgianismIA-v0.2/
├── .env.example
├── .gitignore
├── pyproject.toml
├── requirements.txt
├── scripts/
│   ├── setup.sh
│   └── setup.ps1
├── src/
│   └── trollgianismia/
│       ├── __init__.py
│       ├── __main__.py
│       ├── api.py
│       ├── cli.py
│       ├── config.py
│       ├── engine.py
│       ├── memory.py
│       └── providers/
│           ├── __init__.py
│           ├── base.py
│           └── ollama.py
└── tests/
    ├── test_engine.py
    └── test_memory.py
```

## Próxima etapa

Depois de validar o núcleo, a próxima camada será uma API estável para acesso remoto seguro; depois entram ferramentas, multimodalidade e, por último, o aplicativo. Não há promessa de desempenho igual ao ChatGPT: isso depende dos modelos e do hardware disponíveis.

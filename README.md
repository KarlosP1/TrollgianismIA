# TrollgianismIA

Plataforma experimental de IA local e multimodal. O objetivo é integrar modelos executados em equipamentos controlados pelo usuário, sem depender de créditos de APIs comerciais.

## Estado atual

**Fundação de software — ainda não é uma IA treinada.**

Esta primeira versão contém:
- uma interface de provedor para conectar um modelo local;
- um adaptador para Ollama;
- memória de conversas em SQLite;
- uma interface de linha de comando;
- testes básicos.

Não inclui geração de imagens, música ou vídeo ainda. Esses recursos serão integrados somente quando houver modelos compatíveis e hardware suficiente.

## Requisitos

- Python 3.10 ou superior.
- Para conversar com um modelo: Ollama instalado e em execução em uma máquina acessível pela rede.
- Um modelo baixado no Ollama.

## Instalação

```bash
python -m venv .venv
source .venv/bin/activate       # Linux/macOS
# .venv\\Scripts\\activate    # Windows
pip install -r requirements.txt
```

## Configuração

Copie `.env.example` para `.env` e configure:

```env
TROLLGIANISMIA_PROVIDER=ollama
TROLLGIANISMIA_MODEL=SEU_MODELO
TROLLGIANISMIA_OLLAMA_URL=http://127.0.0.1:11434
TROLLGIANISMIA_DB=./data/conversations.sqlite3
```

O nome do modelo deve corresponder a um modelo que já esteja instalado no Ollama. Não há modelo incluído no repositório.

## Executar

```bash
python -m trollgianismia
```

## Limitações importantes

- O código pode ser editado pelo celular, mas executar modelos grandes no Moto E13 não é realista.
- Para uso local, o Ollama precisa rodar em um computador/servidor compatível. O celular pode ser cliente, se estiver na mesma rede e o servidor estiver configurado para aceitar conexões.
- Não exponha a porta do Ollama diretamente à internet.
- A qualidade e velocidade dependem do modelo e do hardware.

## Próximas etapas

1. Testar o núcleo e a memória.
2. Conectar um modelo local real.
3. Melhorar gerenciamento de contexto e sessões.
4. Adicionar ferramentas com permissões explícitas.
5. Integrar modelos especializados de imagem, áudio e vídeo.
6. Só no final criar interfaces web e móveis.

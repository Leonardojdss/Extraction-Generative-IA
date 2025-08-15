# 🤖 Extraction-Generative-IA

Extração de dados de nota fiscal utilizando IA Generativa

![alt text](image.png)

## 🎯 Visão Geral

Este projeto demonstra como implementar extração automatizada de dados de documentos (notas fiscais) utilizando:

### Funcionalidades Principais

✅ Extração de texto de imagens de notas fiscais (JPG)  
✅ Análise semântica inteligente dos dados extraídos  
✅ Estruturação automática em formato JSON  
✅ API REST para integração fácil  
✅ Tratamento robusto de erros   

## 🏗️ Arquitetura

O sistema segue os princípios da **Arquitetura Limpa** com as seguintes camadas:

```
┌─────────────────┐
│   Controller    │ ← Rotas FastAPI e formatação HTTP
├─────────────────┤
│    Use Case     │ ← Lógica de negócio e orquestração
├─────────────────┤
│    Service      │ ← Serviços de IA (OpenAI) e conversão
├─────────────────┤
│  Infrastructure │ ← Conexões externas (OpenAI API)
├─────────────────┤
│    Domain       │ ← Entidades de negócio (Invoice)
└─────────────────┘
```

### Fluxo de Processamento

1. **Upload** → Recebe imagem JPG via API
2. **Conversão** → Converte para Base64
3. **OCR** → Extrai texto usando IA Generativa
4. **Análise** → Processa semanticamente o texto com IA Generativa
5. **Estruturação** → Converte em objeto estruturado
6. **Resposta** → Retorna dados estruturados

## 🛠 Tecnologias

- **Python 3.12+**
- **FastAPI** - Framework web moderno e rápido
- **OpenAI GPT-4.1** - Modelo de IA para visão e texto
- **Pydantic** - Validação de dados
- **Uvicorn** - Servidor ASGI
- **aiofiles** - Manipulação assíncrona de arquivos

## ⚙️ Configuração

### 1. Clone o repositório
```bash
git clone https://github.com/Leonardojdss/Extraction-Generative-IA.git
cd Extraction-Generative-IA
```

### 2. Crie e ative o ambiente virtual
```bash
python3 -m venv env
source env/bin/activate  # macOS/Linux
# ou
env\Scripts\activate     # Windows
```

### 3. Instale as dependências
```bash
pip install -r requirements.txt
```

### 4. Configure as variáveis de ambiente
Crie um arquivo `.env` na raiz do projeto:
```env
OPENAI_API_KEY=sua_chave_openai_aqui
```

### 5. Execute a aplicação
```bash
uvicorn src.app:app --host 0.0.0.0 --port 8000

### 6. Teste a API
Arquivo de exemplo está na pasta 'examples_docs'

Utilize Postman ou acesse localhost:8000/docs

```bash
curl -X 'POST' \
  'http://localhost:8000/invoice_extraction' \
  -H 'accept: application/json' \
  -H 'Content-Type: multipart/form-data' \
  -F 'file=@Form_1.jpg;type=image/jpeg'
```

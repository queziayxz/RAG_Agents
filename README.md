# RAG_Agents — Perguntas e Respostas sobre PDFs com RAG

Mini projeto de **RAG (Retrieval-Augmented Generation)** que lê um documento PDF, divide o conteúdo em trechos (*chunks*), vetoriza esses trechos e usa uma **LLM do Google (`google-genai`)** para responder perguntas com base nas informações contidas no documento.

Em vez de depender só do que o modelo "sabe", o sistema primeiro busca no documento os trechos mais relevantes para a pergunta e entrega esse contexto à LLM, o que torna as respostas ancoradas no conteúdo do PDF.

---

## Como funciona

```
PDF ──► extração de texto ──► divisão em chunks ──► vetorização (embeddings)
                                                           │
Pergunta ──► vetorização ──► busca dos chunks mais similares
                                                           │
                              chunks + pergunta ──► LLM (google-genai) ──► resposta
```

1. **Leitura do PDF:** o texto do documento é extraído.
2. **Chunking:** o texto é dividido em trechos menores, para que a busca encontre apenas as partes relevantes.
3. **Vetorização:** cada chunk é transformado em um vetor numérico (embedding).
4. **Recuperação:** a pergunta também é vetorizada e comparada com os chunks, retornando os mais próximos.
5. **Geração:** os trechos recuperados são enviados como contexto para a LLM do Google, que gera a resposta.

---

## Bibliotecas utilizadas

- `python-dotenv`: para mexer com os tokens da api
- `langchain`: biblioteca para utilizar o langchain com python
- `langchain-genai`: biblioteca para usar o langchain com a google genai
- `langchain-community`:
- `lanchain-chroma`: será o responsável por fazer a vetorização do banco de dados
- `pypdf`: usado para leitura do pdf e extrair texto

## Autora

**Quezia Emanuelly**
[LinkedIn](https://linkedin.com/in/queziaemanuelly) · [GitHub](https://github.com/queziayxz)

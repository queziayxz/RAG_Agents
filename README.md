# RAG
O rag é um tipo de agente onde o objetivo é fazer perguntas sobre uma base de dados passada para o modelo. Por exemplo nesse projeto,  a base de dados é um pdf onde iremos fazer perguntas sobre ele, e o agente deverá retornar as respostas sobre.

## Arquitetura

Possui 4 componentes nesse processo, `cliente`, `framework`, `LLM`, `banco de dados vetorizado`
- O cliente é quem fará as perguntas para o agente e irá receber as respostas
- O framework é quem fará as intermediações entre todos os outros componentes, no projeto foi utilizado LangChain
- A LLM é o modelo de IA de fato que executará a ação do usuário, pesquisando no bloco de texto a iinformação desejada pelo usuário
- O banco de dados vetorizado ele terá o papel de dividir todo o documento em `chunks`, que serão pedaços menores do documento, por exemplo, 2 páginas do PDF - de 100. Usado para melhorar o desempenho na chamada da LLM, pois as LLMs cobram por tokens na mensagem, quanto menor for a mensagem melhor o desempenho da chamada e a quantidade de tokens. O banco de dados também será resposável por retornar as LLMs apenas o chunk onde a possível localização resposta do usuário estará.

## Bibliotecas utilizadas

- `python-dotenv`: para mexer com os tokens da openia
- `langchain`: biblioteca para utilizar o langchain com python
- `langchain-openai`: biblioteca para usar o langchain com a openia
- `langchain-community`:
- `lanchain-chroma`: será o responsável por fazer a vetorização do banco de dados
- `chromadb`: 
- `openia`: 
- `pypdf`: usado para leitura do pdf e extrair texto
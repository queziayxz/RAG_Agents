from langchain_chroma import Chroma
from langchain_google_genai.embeddings import GoogleGenerativeAIEmbeddings
from langchain_core.prompts import ChatPromptTemplate
from langchain_google_genai.chat_models import ChatGoogleGenerativeAI
from dotenv import load_dotenv

load_dotenv();

PATH_DB = "db"
# model = ChatGoogleGenerativeAI(model="gemini-3.1-flash-lite");
model = ChatGoogleGenerativeAI(model="gemini-3.1-flash-lite-preview");

prompt_tamplate = """
    Responda a pergunda do usuario: {ask}
    com base nessas informações: {informations}
"""

def question_user():
    question = input("O que deseja encontrar? ");

    # carrega o banco de dados armazenado
    embedding = GoogleGenerativeAIEmbeddings(model="models/gemini-embedding-001");
    db = Chroma(persist_directory=PATH_DB, embedding_function=embedding);

    # compara a pergunta do usuario (embbeding) com o seu banco de dados
    # retorna os chunks onde a resposta poderá estar junto com a porcentagem de relevancia
    answers = db.similarity_search_with_relevance_scores(question);
    if(len(answers) == 0):
        print("Não foi possível encontrar uma resposta para a pergunta");
        return;

    texts_result = [];
    for answer in answers:
        text = answer[0].page_content;
        texts_result.append(text);

    informations = "\n\n-------\n\n".join(texts_result);

    # print(informations);
    prompt = ChatPromptTemplate.from_template(prompt_tamplate);
    prompt_value = prompt.invoke({"ask":question, "informations":informations});

    answer_result = model.invoke(prompt_value).content;
    print(answer_result[0]['text']);

question_user();

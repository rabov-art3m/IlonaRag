import os
from dotenv import load_dotenv
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_chroma import Chroma
from langchain_openai import ChatOpenAI
from langchain.schema.runnable import RunnablePassthrough
from langchain.schema.output_parser import StrOutputParser
from langchain_core.prompts import PromptTemplate
from deep_translator import GoogleTranslator

load_dotenv()
# Загрузка АПИ ключа
os.environ['OPENAI_API_KEY'] = os.getenv("OPENAI_API_KEY")
# Асинхронная функция перевода запроса
async def translate_query(query: str) -> str:
    return GoogleTranslator(source="ru", target="en").translate(query)

# Асинхронная функция генерации ответа
async def generate_answer(prompt: PromptTemplate, context: any, query: str) -> str:
    generator = ChatOpenAI(
        model="gpt-4o-mini",
        temperature=0,
        timeout=60,  # Время ожидания запроса
        max_retries=3,
    )

    # Создание пайплайна для обработки данных
    raptor_chain = {
        "context": context,
        "query": RunnablePassthrough(),
    } | prompt | generator

    # Перевод запроса и выполнение пайплайна
    translated_query = await translate_query(query)
    answer = await raptor_chain.ainvoke(translated_query)

    return answer

# Основной пайплайн
async def raptor_pipeline(query: str) -> dict:
    # Получение пути к текущему скрипту
    current_dir = os.path.dirname(os.path.abspath(__file__))

    # Полный путь к файлу main_prompt.txt
    file_path_prompt = os.path.join(current_dir, 'main_prompt.txt')
    
    # Создание шаблона для генерации ответа
    with open(file_path_prompt, 'r') as f:
        prompt = PromptTemplate.from_template(f.read())   

    # Модель получения эмбеддингов
    embeddings = HuggingFaceEmbeddings(model_name="thenlper/gte-small")

    # Загрузка векторного хранилища
    try:
        vectorstore = Chroma(persist_directory='hg_lectures_new_preprocess', embedding_function=embeddings)
        retriever = vectorstore.as_retriever(search_kwargs={"k": 25})
    except Exception as e:
        raise RuntimeError(f"Ошибка загрузки векторного хранилища: {str(e)}")

    # Генерация ответа
    try:
        answer = await generate_answer(prompt, retriever, query)
        response_content = answer.content
        tokens_used = answer.usage_metadata.get('total_tokens', None)  # Проверяем метаданные использования
    except Exception as e:
        raise RuntimeError(f"Ошибка в процессе ответа: {str(e)}")

    # Формируем результат для использования
    return {
        "answer": response_content,
        "tokens_used": tokens_used
    }

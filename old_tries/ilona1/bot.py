import os
import telebot
from langchain.prompts import PromptTemplate
from langchain_community.chat_models import ChatOllama
from langchain_core.output_parsers import JsonOutputParser, StrOutputParser
from langchain_community.vectorstores import Chroma
from langchain_community.embeddings import GPT4AllEmbeddings
from langchain_core.documents.base import Document
from deep_translator import GoogleTranslator


def display_docs(docs):
    print('DOCS CONTENT:')
    for doc in docs:
        print(doc.page_content)
    print()


local_llm = 'llama3'
llm = ChatOllama(model=local_llm, format="json", temperature=0)

documents = []
for path in os.listdir(f'data/base_new'):
    rows = open(f'data/base_new/{path}', 'r').read().split('\n')

    for x in rows:
        x = x.split('--')
        if len(x) == 2 and len(x[0].strip()) > 0 and len(x[1].strip()) > 0:
            documents.append(Document(page_content=f'{x[0].strip()} - {x[1].strip()}'))

vectorstore = Chroma.from_documents(
    documents=documents,
    collection_name="rag-chroma",
    embedding=GPT4AllEmbeddings(),
)
retriever = vectorstore.as_retriever()

prompt = PromptTemplate(
    template="""|begin_of_text|>system You are Ilona, an assistant specialized in providing comprehensive responses for founders looking to develop their startups. You have a friendly, supportive, and slightly humorous tone. You should use the information retrieved by the RAG, combined with the knowledge of the LLM, to construct your answer. Remember:
- You know everything about startups from scratch to Series A and can guide founders to build projects without external funding.
- Provide moral and mental support to founders while maintaining a positive and slightly ironic tone.
- Do not discuss topics like sex, politics, or war, and end the conversation politely if they arise.
- For investor contact requests, refer them to RoynDC.
- If you don't know the answer, say "I'll think about it" and refer the question to technical support.
- Engage with people in a way that's relatable to both seasoned entrepreneurs and less savvy individuals.

    Question: {question} 
    Context: {context} 
    Answer:  <|eot_id|><|start_header_id|>assistant<|end_header_id|>""",
    input_variables=["question", "context"],
)

rag_chain = prompt | llm | StrOutputParser()

# Initialize Telebot
bot_token = '7060082026:AAHaCKMC05gzpLGD8Fni8A_98pQJWJrZw_A'
bot = telebot.TeleBot(bot_token)

@bot.message_handler(commands=['start', 'help'])
def send_welcome(message):
    bot.reply_to(message, "Hi! I'm a Startup Assistant Bot. Ask me any question about starting and managing your startup!")

@bot.message_handler(func=lambda message: True)
def handle_message(message):
    question = message.text
    english_text = GoogleTranslator(source='ru', target='en').translate(question)
    docs = retriever.invoke(english_text)
    display_docs(docs)
    response = rag_chain.invoke({"context": docs, "question": question})

    translated = GoogleTranslator(source='en', target='ru').translate(response)
    bot.reply_to(message, translated)

bot.polling()

Чтобы прочитать базу векторную базу, необходимо выполнить данный код:

```python
from langchain_community.vectorstores import Chroma
from langchain.embeddings import HuggingFaceEmbeddings

persist_directory = r"data/hg_lectures" # Указываем дирректорию базы

embd = HuggingFaceEmbeddings(model_name="thenlper/gte-small") # Указываем модель для эмбеддингов

loaded_vectorstore = Chroma(persist_directory=r'data\hg_lectures', embedding_function=embd) # Сохраняем загруженую векторную базу
```

* hg_lectures_old_preprocess - база знаний с данными из hugging face + лекции(предобработанные с аномалиями).

* hg_lectures_new_preprocess - база знаний с данными из hugging face + лекции(предобработанные по новым методикам).

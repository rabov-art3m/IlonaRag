# ilona2

## Команда разработки

1. [Артем](https://t.me/artemrabov_ds) - TeamLead/Developer

2. [Кирилл](https://t.me/KirillAlv) - Developer

3. [Александр](https://t.me/bulo4ka_makovaya) - Developer

4. [Илья](https://t.me/ikoryaev) - Developer

5. [Вадим](https://t.me/vadimbugakov) - Product Manager/Developer

6. [Тим](https://t.me/headlinerme_dev) - TelegramBot Developer

## Файловая структура:
    
* data: 
    * * knowledge_data - база знаний для Илоны(предобработанные данные).
    * * storage - хранилище всех данных(не предобработанные данные, предобработанные по версиям).
    * * validation - данные для валидации.

* ilona2_raptor - папка, содержащая в себе реализацию RAPTOR в ноутбуке, а также py файл с кодом RAPTOR для бота.

* old_tries - папка, содержащая в себе старые попытки реализации Илоны.

* prod - main папка с готовым кодом бота.

* transcriber - папка, содержащая в себе транскрибатор(whisper large-v2), а также выгрузку и разбивку аудио дорожек на чанки.

* validation - папка, содержащая в себе проведенные валидации для проекта.

* * ilona2_rag_baseline.ipynb - baseline решение илоны в блокноте с помощью RAG на BM25.

* * main_prompt.txt - основной промпт для Илоны.
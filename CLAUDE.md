# Integration ELEVENLABS and BITRIX

# Target
- Необходимо получить список элементов смарт-процесса bitrix24
- По каждому элементу запустить звонки с подстановкой соответствующих полей
- Получить результат

# Tests
- Для тестов всегда используем только один элемент id=786

# Architecture
```
moll-elevenlabs/
└── src/
    ├── main.py               # Запускаем скрипт
    ├── constants.py          # Константы
    ├── config.py             # конфиг приложения
    └──services/
        ├── bitrix.py             # Сервис для работы с api bitrix
        ├── elevenlabs.py         # Инструменты для работы с api elevenlabs
        ├── prompts.py            # Промпт который находится в elevenlabs, тут он просто для наглядности
        └── orchestrator.py       # Выполнение основной логики приложения
```
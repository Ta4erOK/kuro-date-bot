# KURO DATE — бот (@date_kuro_bot)

Бот-запускалка Telegram Mini App **KURO DATE** — рандомайзер свиданий.

- Mini App: https://ta4erok.github.io/kuro-date-twa/
- Исходники Mini App: https://github.com/Ta4erOK/kuro-date-twa

## Что делает

- `/start` — приветствие + кнопка «🎲 Открыть KURO DATE» (Web App)
- Постоянная кнопка меню слева от поля ввода — тоже открывает Mini App
- Любой другой текст — короткий ответ с кнопкой запуска

## Файлы

- `bot.py` — весь бот (aiogram 3, long polling)
- `Dockerfile` — образ для BotHost (python:3.11-slim)
- `requirements.txt` — aiogram==3.22.0, python-dotenv==1.1.1
- `.env.example` — шаблон переменных окружения

## Переменные окружения

| Имя | Значение |
| --- | --- |
| `BOT_TOKEN` | токен от @BotFather (@date_kuro_bot) |
| `MINIAPP_URL` | ссылка на Mini App (по умолчанию https://ta4erok.github.io/kuro-date-twa/) |

## Запуск

```bash
pip install -r requirements.txt
python bot.py
```

На хостинге (BotHost): репозиторий с `Dockerfile`, переменные окружения `BOT_TOKEN` и `MINIAPP_URL`, главный файл `bot.py`.

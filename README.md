# 📌 Bitrix24 Helpdesk Bot

Асинхронный бот для Bitrix24 (imbot.v2) с поддержкой:

* imbot.v2 API
* команд
* мультиязычных сообщений
* очереди событий (Redis)
* retry + rate limit
* DI-контейнер

---

# 🚀 Возможности

* Регистрация бота и команд
* Обработка событий ботов Bitrix (`ONIMBOTV2JOINCHAT`, `ONIMBOTV2MESSAGEADD`, `ONIMBOTV2COMMANDADD`)
* Командная архитектура (`CommandFactory`)
* Мультиязычные сообщения (`MessagesProvider`)
* Работа с CRM (тикеты через `crm.item.list`)
* Redis-очередь событий
* Расширяемая архитектура (DDD + Ports/Adapters)

---

# ⚙️ Установка

## 1. Клонирование

```bash
git clone <repo>
cd project
```

## 2. .env

Создать `.env`:

```env
BITRIX_WEBHOOK=https://your-domain/rest/...
BOT_TOKEN=your_bot_token

REDIS_URL=redis://redis:6379

TICKETS_ENTITY_TYPE_ID=180
TICKETS_NEW_STAGE_IDS=DT180_52:NEW,DT180_52:SENT_TO_PERFORMER
TICKETS_IN_PROGRESS_STAGE_IDS=DT180_52:IN_PROGRESS
TICKETS_DONE_STAGE_ID=DT180_52:SUCCESS
TICKETS_CLOSE_DATE_FIELD=closedate
```

---

## 3. Конфиги

### `config/bot.json`

```json
{
  "code": "helpdesk_bot",
  "properties": {
    "name": "Helpdesk Bot",
    "workPosition": "Бот Helpdesk"
  }
}
```

### `config/chats.json`

```json
[
  {
    "type": "collab",
    "company_id": 123,
    "dialog_id": "chat456"
  }
]
```

---

## 4. Запуск

```bash
docker-compose up -d
```

---

# 🔄 Как работает бот

## 1. Fetcher

* дергает `imbot.v2.Event.get`
* кладёт события в Redis

## 2. Worker

* читает очередь
* отправляет typing (`InputAction`)
* передаёт событие в `EventRouter`

## 3. Router

* определяет тип события
* вызывает нужный use-case

---

# 💬 Команды

## `/last_tickets`

Выводит последние тикеты компании:

* название
* стадия
* дата закрытия

Пример UI (GRID):

```
Название:     Заявка #123
Стадия:       В работе
Дата:         09.06.2025 03:00
```

---

# 🌍 Мультиязычность

Файл: `config/messages.json`

Пример:

```json
{
  "ru": {
    "ticket": {
      "stage_new": { "text": "🆕 Новый" }
    }
  }
}
```

Использование:

```python
self.messages_provider.get_text("ticket.stage_new", lang="ru")
```

---

# 🧱 MessagesProvider

Поддерживает:

* вложенные ключи (`ticket.stage_new`)
* разные языки
* chat_type (`admin`, `collab`)

Методы:

```python
get_text(key, lang)
get(key, lang) -> {text, attach}
get_raw(key)
```

---

# 🧩 Команды

Добавление новой команды:

## 1. Создать класс

```python
class MyCommand:
    async def execute(self, event, chat_cfg):
        ...
```

## 2. Зарегистрировать

```python
CommandFactory({
    "/my_command": MyCommand(...).execute
})
```

## 3. Добавить в Bitrix

```python
register_command(...)
```

---

# 📦 MessageBuilder

Удобная сборка ответа:

```python
MessageBuilder()\
    .set_text("Hello")\
    .set_keyboard({...})\
    .set_attach({...})\
    .build(dialog_id)
```

---

# 🔌 Bitrix API

Используется:

* `imbot.v2.Bot.register`
* `imbot.v2.Command.register`
* `imbot.v2.Event.get`
* `imbot.v2.Chat.Message.send`
* `crm.item.list`

---

# 🛠️ Управление через manage.sh

Скрипт manage.sh упрощает работу с проектом (Docker).

## 📋 Интерактивный режим (меню)

Запуск без аргументов:

./manage.sh

Доступные действия:

```
🚀 Start (foreground) — запуск в текущем терминале
🚀 Start (background) — запуск в фоне
🛑 Stop — остановка контейнеров
🔄 Restart bot — перезапуск бота
📜 Logs (bot) — логи бота
📜 Logs (all) — все логи
🏗️ Build — сборка контейнеров
🐚 Exec — вход в контейнер
📊 Status — статус контейнеров
```

## Можно использовать напрямую:

```bash
./manage.sh up            # запуск (foreground)
./manage.sh up -d         # запуск в фоне
./manage.sh down          # остановка
./manage.sh restart       # перезапуск бота
./manage.sh logs          # логи бота
./manage.sh logs-all      # все логи
./manage.sh build         # сборка
./manage.sh exec          # bash в контейнере
./manage.sh status        # статус
```

---

# 📊 Логирование

Настраивается через `.env`:

```env
ENABLE_FILE_LOG=true
ENABLE_CLI_LOG=true
LOG_LEVEL=info
```

---

# ⚠️ Ошибки конфигурации

Все ошибки `.env` валидируются через Pydantic.

Пример:

```
[CONFIG ERROR]
Invalid .env configuration
```

---



# Примеры для API MobProxies

[English](README.md) | Русский | [Українська](README.uk.md)

Короткие программы для API сервиса [MobProxies](https://mobproxies.com/ru/) — приватных мобильных прокси 4G/LTE в Украине, в сети Kyivstar. Они получают список ваших прокси, меняют IP и открывают страницы через прокси.

## Быстрый старт

Создайте API-ключ в [кабинете](https://mobproxies.com/ru/dashboard#api) и запишите его в переменную `MOBPROXIES_API_KEY`.

Linux, macOS:

```bash
export MOBPROXIES_API_KEY="mp_live_YOUR_KEY"
```

Windows PowerShell:

```powershell
$env:MOBPROXIES_API_KEY = "mp_live_YOUR_KEY"
```

Затем запустите любой пример:

```bash
pip install -r python/requirements.txt
python python/change_ip.py

node node/change-ip.mjs
```

Python 3.9 или новее; Node.js 24.5 или новее; для Playwright нужен Google Chrome.

## Примеры

| Файл | Что делает |
|---|---|
| [`curl/examples.sh`](curl/examples.sh) | Основные запросы без программы: цены, список прокси, таймер смены IP, личная ссылка, смена IP, HTTP и SOCKS5 |
| [`python/change_ip.py`](python/change_ip.py) | Показывает ваши прокси, меняет IP первого и открывает через него страницу |
| [`python/new_ip_every_n_pages.py`](python/new_ip_every_n_pages.py) | Открывает список страниц и берёт новый IP через каждые несколько штук |
| [`python/same_settings_for_all.py`](python/same_settings_for_all.py) | Ставит всем вашим прокси одинаковый отпечаток (p0f), DNS и таймер смены IP |
| [`python/playwright_browser.py`](python/playwright_browser.py) | Открывает страницу в Google Chrome через прокси с помощью Playwright |
| [`node/change-ip.mjs`](node/change-ip.mjs) | То же, что `change_ip.py`, но на Node.js и без дополнительных пакетов |

Файлы `python/mobproxies.py` и `node/mobproxies.mjs` — небольшая заготовка для работы с API. Её можно скопировать в свой проект.

## Полезно знать

- Один прокси меняет IP не чаще раза в 15 секунд. На более ранний запрос приходит ошибка 429, примеры ждут и повторяют его.
- Если оператору нужно больше времени, приходит ответ `pending`. Тогда примеры сами дожидаются нового IP.
- При смене IP открытые соединения прокси обрываются.
- Пока включён таймер смены IP, API сам IP не меняет и отвечает 409.
- HTTP и SOCKS5 работают на одном порту.

## Берегите ключ

Ключ управляет всеми прокси вашего аккаунта и видит их пароли. Не пишите его в коде и не публикуйте. Потратить баланс он не может: покупка и продление есть только в кабинете. Если ключ попал к чужим, отзовите его в кабинете.

## Нейросети

Claude, Cursor и VS Code могут управлять вашими прокси через наш MCP-сервер `https://mobproxies.com/mcp`. Например, в Claude Code:

```bash
claude mcp add --transport http mobproxies https://mobproxies.com/mcp --header "x-api-key: mp_live_YOUR_KEY"
```

Настройки для других программ есть в [документации MCP](https://mobproxies.com/ru/docs/mcp).

## Ссылки

- [Документация API](https://mobproxies.com/ru/docs/api)
- [Описание OpenAPI для Postman и генераторов кода](https://mobproxies.com/openapi.json)
- [Статья: смена IP мобильного прокси по API](https://mobproxies.com/ru/guides/mobile-proxy-rotation-api)

Вопросы: support@mobproxies.com

Лицензия: [MIT](LICENSE)

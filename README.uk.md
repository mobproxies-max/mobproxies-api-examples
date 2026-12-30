# Приклади для API MobProxies

[English](README.md) | [Русский](README.ru.md) | Українська

Короткі програми для API сервісу [MobProxies](https://mobproxies.com/uk/) — приватних мобільних проксі 4G/LTE в Україні, у мережі Kyivstar. Вони отримують список ваших проксі, змінюють IP і відкривають сторінки через проксі.

## Швидкий старт

Створіть API-ключ у [кабінеті](https://mobproxies.com/uk/dashboard#api) і запишіть його у змінну `MOBPROXIES_API_KEY`.

Linux, macOS:

```bash
export MOBPROXIES_API_KEY="mp_live_YOUR_KEY"
```

Windows PowerShell:

```powershell
$env:MOBPROXIES_API_KEY = "mp_live_YOUR_KEY"
```

Потім запустіть будь-який приклад:

```bash
pip install -r python/requirements.txt
python python/change_ip.py

node node/change-ip.mjs
```

Python 3.9 або новіший; Node.js 24.5 або новіший; для Playwright потрібен Google Chrome.

## Приклади

| Файл | Що робить |
|---|---|
| [`curl/examples.sh`](curl/examples.sh) | Основні запити без програми: ціни, список проксі, таймер зміни IP, особисте посилання, зміна IP, HTTP і SOCKS5 |
| [`python/change_ip.py`](python/change_ip.py) | Показує ваші проксі, змінює IP першого й відкриває через нього сторінку |
| [`python/new_ip_every_n_pages.py`](python/new_ip_every_n_pages.py) | Відкриває список сторінок і бере нову IP через кожні кілька штук |
| [`python/same_settings_for_all.py`](python/same_settings_for_all.py) | Ставить усім вашим проксі однаковий відбиток (p0f), DNS і таймер зміни IP |
| [`python/playwright_browser.py`](python/playwright_browser.py) | Відкриває сторінку в Google Chrome через проксі за допомогою Playwright |
| [`node/change-ip.mjs`](node/change-ip.mjs) | Те саме, що `change_ip.py`, але на Node.js і без додаткових пакетів |

Файли `python/mobproxies.py` і `node/mobproxies.mjs` — невелика заготовка для роботи з API. Її можна скопіювати у свій проєкт.

## Корисно знати

- Один проксі змінює IP не частіше разу на 15 секунд. На раніший запит приходить помилка 429, приклади чекають і повторюють його.
- Якщо оператору потрібно більше часу, приходить відповідь `pending`. Тоді приклади самі дочікуються нової IP.
- Під час зміни IP відкриті з’єднання проксі обриваються.
- Поки ввімкнено таймер зміни IP, API сам IP не змінює й відповідає 409.
- HTTP і SOCKS5 працюють на одному порту.

## Бережіть ключ

Ключ керує всіма проксі вашого акаунта й бачить їхні паролі. Не пишіть його в коді й не публікуйте. Витратити баланс він не може: купівля та продовження є лише в кабінеті. Якщо ключ потрапив до чужих, відкличте його в кабінеті.

## Нейромережі

Claude, Cursor і VS Code можуть керувати вашими проксі через наш MCP-сервер `https://mobproxies.com/mcp`. Наприклад, у Claude Code:

```bash
claude mcp add --transport http mobproxies https://mobproxies.com/mcp --header "x-api-key: mp_live_YOUR_KEY"
```

Налаштування для інших програм є в [документації MCP](https://mobproxies.com/uk/docs/mcp).

## Посилання

- [Документація API](https://mobproxies.com/uk/docs/api)
- [Опис OpenAPI для Postman і генераторів коду](https://mobproxies.com/openapi.json)
- [Стаття: зміна IP мобільного проксі через API](https://mobproxies.com/uk/guides/mobile-proxy-rotation-api)

Питання: support@mobproxies.com

Ліцензія: [MIT](LICENSE)

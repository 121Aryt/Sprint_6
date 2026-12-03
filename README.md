# Sprint_6 — UI-тесты сервиса «Яндекс.Самокат»

Проект содержит UI-автотесты сервиса «Яндекс.Самокат» с использованием Selenium, pytest, Page Object Model и Allure.

## Структура проекта

- `pages/` — Page Object классы главной страницы, формы заказа и базовой страницы.
- `tests/` — тесты FAQ, оформления заказа и переходов по логотипам.
- `conftest.py` — фикстура запуска и закрытия Firefox.
- `requirements.txt` — зависимости проекта.
- `allure-results/` — результаты последнего запуска тестов; эту папку нужно загрузить на GitHub.

## Установка и запуск на Windows 11

1. Установи Python 3.10 или новее и Mozilla Firefox.
2. Открой папку проекта в VS Code.
3. Создай виртуальное окружение:

   ```powershell
   py -m venv .venv
   ```

4. Активируй его:

   ```powershell
   .venv\Scripts\Activate.ps1
   ```

5. Установи зависимости:

   ```powershell
   pip install -r requirements.txt
   ```

6. Запусти тесты и сохрани результаты Allure:

   ```powershell
   pytest -v --alluredir=allure-results
   ```

7. Посмотри отчёт:

   ```powershell
   allure serve allure-results
   ```

Для команды `allure serve` должен быть установлен Allure Commandline.

## Важно перед отправкой на GitHub

- Не добавляй в репозиторий `.venv/`, `__pycache__/`, `.pytest_cache/`, файлы `*.pyc` и папку `allure-report/`.
- Папку `allure-results/` не исключай из Git: по заданию результаты прогона Allure нужно загрузить в репозиторий.
- После каждого исправления запусти тесты заново, чтобы в `allure-results/` лежали актуальные результаты.
```bash
pytest -v
```

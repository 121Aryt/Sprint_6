# Sprint_6 — UI-тесты сервиса «Яндекс.Самокат»

## Структура

- `pages/` — Page Object классы главной страницы и формы заказа.
- `tests/` — тесты аккордеона, оформления заказа и логотипов.
- `conftest.py` — фикстура запуска и закрытия Firefox.
- `requirements.txt` — зависимости проекта.

## Установка (Windows 11)

1. Установи Python 3.10+ и Mozilla Firefox.
2. Открой папку проекта в VS Code.
3. Создай и активируй виртуальное окружение:

```powershell
py -m venv .venv
.venv\Scripts\activate
```

4. Установи зависимости:

```powershell
python -m pip install -r requirements.txt
```

5. Запусти тесты:

```powershell
pytest -v
```

Selenium Manager обычно самостоятельно загружает подходящий GeckoDriver при первом запуске. Для этого нужен доступ в интернет.

## Allure

Установи Allure Commandline отдельно (например, через `scoop install allure`), затем выполни:

```powershell
pytest --alluredir=allure-results
allure serve allure-results
```

Для генерации статического отчёта:

```powershell
allure generate allure-results --clean -o allure-report
```

## Важно

После первого запуска проверь локаторы на актуальной версии учебного сайта. Если сайт изменил разметку или тексты, соответствующие локаторы в `pages/` нужно обновить. Для сдачи проекта добавь в GitHub исходники, `requirements.txt`, README и результаты Allure, если это требуется наставником. Не добавляй `.venv`, `__pycache__` и `.pytest_cache`.

## ������ ����������

��� ������� ���� ������ ������� �������:

```bash
pytest -v
```

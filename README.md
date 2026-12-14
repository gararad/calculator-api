Данный репозиторий показывает наличие для простой ПО (калькулятор) следующих компонентов:
1) API
2) Docker
3) Инструменты безопасности кода

## Запуск

Запустите бэкенд на порту `8000`:

```bash
python -m uvicorn app.backend:app --host 0.0.0.0 --port 8000
```

Запустите отдельный фронтенд-сервер на порту `3000`:

```bash
python app/frontend.py
```

После запуска откройте `http://localhost:3000/`. Файлы фронтенда находятся в
каталоге `app/static`, а API доступен по маршрутам `/add`, `/subtract`,
`/multiply` и `/divide`.

## Docker

```bash
docker build -t calculator-api .
docker run --rm -p 8000:8000 -p 3000:3000 calculator-api
```

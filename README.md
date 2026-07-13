# VER436SIA — GitHub Test Build

Минимальная воспроизводимая сборка для проверки Git, GitHub, FastAPI и локального UX.

## Запуск

```bat
scripts\bootstrap_env.bat
scripts\run_dev.bat
```

Открыть:
- UX: http://127.0.0.1:8000/
- Swagger: http://127.0.0.1:8000/docs
- Health: http://127.0.0.1:8000/health

## GitHub

```bat
git init
git add .
git commit -m "Initial VER436SIA GitHub test build"
git branch -M main
git remote add origin https://github.com/YOUR_USERNAME/YOUR_REPOSITORY.git
git push -u origin main
```

## Честная граница
Эта сборка проверяет Git/runtime/API/UX. Реальные госисточники, RAG, persistent graph и прогноз пока не подключены.

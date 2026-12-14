# CI/CD Student Project

[![CI Status](https://github.com/Knait0v/ci-cd-student-project/actions/workflows/ci.yml/badge.svg?branch=main)](https://github.com/Knait0v/ci-cd-student-project/actions/workflows/ci.yml)

Учебный калькулятор на Python и автоматические проверки GitHub Actions.

## Что проверяет workflow

- Шесть тестов отдельно на Python 3.8, 3.9 и 3.10.
- Покрытие исходников тестами: 100%.
- Стиль кода: flake8.
- Анализ безопасности: Bandit.
- Отчёты XML/HTML сохраняются как artifacts.

Запуск: push в main или develop, pull request в main либо вручную через Actions.
После успеха всей матрицы test запускаются lint и security.

## Локальный запуск

```powershell
python -m pip install -r requirements.txt
python -m pytest tests/ -v
python -m pytest tests/ --cov=src --cov-report=xml --cov-report=html --cov-fail-under=100
python -m pip install -r requirements-dev.txt
python -m flake8 src/ tests/ --count --show-source --statistics --max-line-length=100
python -m bandit -r src/ -f html -o security-report.html
```

## Примечания

Версии Python и pytest сохранены по заданию. Используется Ubuntu 22.04,
поскольку Python 3.8 и 3.9 недоступны на Ubuntu 24.04 в setup-python.
Codecov включается при добавлении секрета CODECOV_TOKEN. Без токена шаг
пропускается, а отчёты покрытия доступны в artifacts GitHub Actions.
Публикация сайта и уведомления Slack в основной workflow не включены.

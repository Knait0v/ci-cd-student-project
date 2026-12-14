# CI/CD Student Project

Учебный калькулятор на Python и workflow автоматической проверки.

Репозиторий: https://github.com/Knait0v/ci-cd-student-project

Текущий статус автоматических проверок отображается на бейдже ниже.
Для бейджа после создания репозитория запустите:

```powershell
python configure_badge.py YOUR_USERNAME
```

<!-- CI_BADGE -->
[![CI Status](https://github.com/Knait0v/ci-cd-student-project/actions/workflows/ci.yml/badge.svg)](https://github.com/Knait0v/ci-cd-student-project/actions/workflows/ci.yml)

## Локальный запуск

Из корня проекта в Python 3.8, 3.9 или 3.10:

```powershell
python -m pip install -r requirements.txt
python -m pytest tests/ -v
python -m pytest tests/ --cov=src --cov-report=xml --cov-report=html --cov-fail-under=100
```

Проверки стиля и безопасности (Python 3.10):

```powershell
python -m pip install -r requirements-dev.txt
python -m flake8 src/ tests/ --count --show-source --statistics --max-line-length=100
python -m bandit -r src/ -f html -o security-report.html
```

## Как работает CI

Push в main или develop, либо pull request в main запускает workflow.
Матрица test выполняет шесть тестов отдельно на Python 3.8, 3.9 и 3.10.
Только после успеха всей матрицы запускаются lint и security.
XML/HTML-покрытие и HTML-отчёт Bandit сохраняются как artifacts.
Codecov включается, когда в репозиторий добавлен секрет CODECOV_TOKEN.
Без токена этот шаг пропускается, отчёты остаются в artifacts.

## Что нужно сделать на GitHub

1. Создать репозиторий ci-cd-student-project с основной веткой main.
2. Загрузить содержимое этой папки, включая .github/workflows/ci.yml.
3. Указать свой логин для бейджа и загрузить обновлённый README.md.
4. Открыть Actions, дождаться успешного запуска всех трёх jobs.
5. При необходимости подключить Codecov и добавить CODECOV_TOKEN в Secrets.

Python 3.8–3.10 и версии pytest сохранены по условиям задания.
Actions обновлены по официальной документации; отчёт Bandit не скрывает ошибки.
Дополнительные задания с публикацией сайта и Slack в основной workflow не включены.

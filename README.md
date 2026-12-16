# Королевский обменник

[![CI](https://github.com/flsmoon/gitik/actions/workflows/ci.yml/badge.svg)](https://github.com/flsmoon/gitik/actions/workflows/ci.yml)

Небольшая программа на Python, которая переводит волшебные валюты королевства друг в друга. Учебный проект для лабораторной работы «Git: от локального репозитория до Pull Request».

Главная валюта королевства — королевская корона. Курсы всех остальных валют заданы в коронах, поэтому любой обмен идёт через них.

## Валюты королевства

| Код | Валюта | Курс в коронах |
| --- | --- | --- |
| CRN | Королевская корона | 1 |
| PRL | Розовая жемчужина | 12 |
| STR | Щепотка звёздной пыльцы | 0,25 |
| MNL | Лунный леденец | 0,5 |
| RBN | Шёлковая лента | 2 |

Курсы хранятся в файле `rates.py`.

## Требования

Python 3.8 или новее. Сторонние библиотеки не нужны.

## Как пользоваться

В модуле `converter.py` три функции:

- `to_crowns(amount, code)` — перевести сумму в валюте `code` в короны;
- `from_crowns(amount, code)` — перевести короны в валюту `code`;
- `convert(amount, src, dst)` — перевести сумму из валюты `src` в валюту `dst`.

Пример:

```python
>>> import converter
>>> converter.to_crowns(3, "PRL")
36
>>> converter.from_crowns(3, "MNL")
6.0
>>> converter.convert(1, "PRL", "STR")
48.0
```

Одна розовая жемчужина стоит 12 корон, а за 12 корон дают 48 щепоток звёздной пыльцы.

## Тесты

```
python3 -m unittest -v
```

Тесты лежат в `test_converter.py` и проверяют обмен в обе стороны для каждой валюты.

## Автоматические проверки

При каждом Pull Request в `main` GitHub Actions запускает две проверки:

- **tests** (`.github/workflows/ci.yml`) — прогоняет тесты на Ubuntu 24.04;
- **trufflehog** (`.github/workflows/secret-scan.yml`) — ищет в коде пароли, токены и закрытые ключи.

Ветка `main` защищена: изменения попадают в неё только через Pull Request и только когда обе проверки прошли.

## Структура проекта

```
.
├── .github/
│   ├── pull_request_template.md
│   └── workflows/
│       ├── ci.yml
│       └── secret-scan.yml
├── .gitignore
├── README.md
├── converter.py
├── rates.py
└── test_converter.py
```

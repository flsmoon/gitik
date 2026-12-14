# Королевский обменник
Переводит волшебные валюты королевства друг в друга. Учебный проект для лабораторной
работы по Git.

Тесты запускаются командой: python3 -m unittest -v

Нужен Python 3.8 или новее.

## Валюты королевства

- CRN: королевская корона, главная валюта
- PRL: розовая жемчужина, 12 корон
- STR: щепотка звёздной пыльцы, четверть короны

## Пример

    >>> import converter
    >>> converter.convert(1, "PRL", "STR")
    48.0

## Пример

    >>> import converter
    >>> converter.convert(1, "PRL", "STR")
    48.0

Второй клон нужен для проверки синхронизации.

![CI](https://github.com/flsmoon/git-lab/actions/workflows/ci.yml/badge.svg)

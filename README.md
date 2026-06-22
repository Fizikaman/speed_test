# Internet Speed Meter

Простой CLI-скрипт для замера скорости скачивания файла по URL.

Скрипт последовательно выполняет несколько запросов к указанному адресу, скачивает данные и считает:

- среднее время успешного запроса;
- общий объем скачанных данных;
- среднюю скорость скачивания в MB/s.

## Требования

Python 3.10+

Внешние зависимости не нужны. Используется только стандартная библиотека Python.

## Установка

Склонировать репозиторий:

```bash
git clone https://github.com/Fizikaman/speed_test.git
cd speed_test
```

## Запуск

Базовый запуск:

```bash
python speed_test.py "https://ash-speed.hetzner.com/100MB.bin"
```

По умолчанию скрипт выполнит 10 запросов с тайм-аутом 60 секунд.

## Параметры

```bash
python speed_test.py URL [OPTIONS]
```

### URL

Адрес тяжелого файла или картинки, которую нужно скачать.

### `-n`, `--requests`

Количество запросов.

По умолчанию:

```bash
10
```

Пример:

```bash
python speed_test.py "https://ash-speed.hetzner.com/100MB.bin" -n 5
```

### `-t`, `--timeout`

Тайм-аут одного запроса в секундах.

По умолчанию:

```bash
60
```

Пример:

```bash
python speed_test.py "https://ash-speed.hetzner.com/100MB.bin" -t 120
```

### Комбинированный пример

```bash
python speed_test.py "https://ash-speed.hetzner.com/100MB.bin" -n 5 -t 120
```

## Пример вывода

```text
Request 1...
Request 1: 4.21 sec, 100.00 MB
Request 2...
Request 2: 4.10 sec, 100.00 MB

Successful requests: 2/2
Average request time: 4.15 sec
Downloaded: 200.00 MB
Speed: 24.10 MB/s
```

## Обработка ошибок

Если один из запросов завершится ошибкой или тайм-аутом, скрипт не упадет, а продолжит выполнение следующих запросов.

Скорость считается только по успешным запросам.
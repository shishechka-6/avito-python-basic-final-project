# Анализ данных о Нобелевских лауреатах

- Данные о лауреатах загружаются через [API Нобелевского комитета](https://api.nobelprize.org/2.1/laureates)
- Вложенные словари приводятся к плоскому виду с помощью конфигов
- Проводится EDA: пропуски, повторы и разрывы в `id`
- Анализ двух тем: топ стран по числу премий и отказы от премий
- pandas и numpy не используются

## Структура проекта

```
final-project/
├── final_project_solution.ipynb       — решение: загрузка, обработка, EDA, анализ, выводы
├── laureates_countries_task__8_.ipynb — текст задания
├── README.md                          — описание проекта и запуска
├── requirements.txt                   — зависимости
├── pytest.ini                         — настройки pytest: где искать тесты и модули
├── src/
│   ├── __init__.py                    — делает src пакетом, чтобы из него импортировать
│   ├── json_dict_processing.py        — извлечение значений из вложенных словарей по конфигу
│   ├── prizes_configs.py              — конфиг и обработчик премий
│   ├── laureates_configs.py           — конфиги и обработчики людей и организаций
│   ├── dataset_helpers.py             — фильтрация, группировка, применение метрик, подсчет пропусков
│   ├── aggregations.py                — среднее, медиана, максимум, количество, топ-N
│   └── atribute_manager.py            — добавление нового поля в записи
└── tests/
    ├── test_json_dict_processing.py   — тесты обработки вложенных словарей
    ├── test_prizes_configs.py         — тесты обработки премий
    ├── test_laureates_configs.py      — тесты обработки людей и организаций
    ├── test_dataset_helpers.py        — тесты фильтрации, группировки и пропусков
    ├── test_aggregations.py           — тесты метрик
    └── test_atribute_manager.py       — тесты добавления поля
```

## Установка

Нужен Python 3.10 или новее

```bash
cd final-project
python3 -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate
pip install -r requirements.txt
```

## Запуск

Ноутбук: открыть `final_project_solution.ipynb` в Jupyter или VS Code и выполнить Restart & Run All. Для загрузки данных нужен интернет

```bash
jupyter notebook final_project_solution.ipynb
```

Тесты запускаются из папки `final-project`:

```bash
python3 -m pytest -q
```

Проверка стиля кода flake8, тоже из папки `final-project`:

```bash
python3 -m flake8 src tests
```

## Результаты

- Собраны данные о 1028 лауреатах: 1000 людей и 28 организаций, повторов `id` нет, пропусков меньше 1%
- Больше всего премий у США (309), они лидируют во всех предметах, кроме литературы, где первая Франция
- Число премий у США росло весь 20 век, пик пришелся на 2000-е
- От премии отказывались 3 раза, в литературе и премии мира

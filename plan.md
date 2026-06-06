Создай новый Python-репозиторий для вычислительного эксперимента по сравнению стандартного генетического алгоритма `GA` и гендерного генетического алгоритма `GGA` по числу растущих схем.

Постановку задачи, план работы и финальный отчёт в Codex пиши на русском языке.

Но все артефакты проекта должны быть на английском языке:

* code;
* comments;
* docstrings;
* README;
* file names;
* module names;
* function names;
* variable names;
* plot titles;
* axis labels;
* legends;
* saved figure names.

Не используй русский язык внутри кода, README и подписей на рисунках.

---

## 1. Входные файлы

Я приложу два файла:

### `GGA_theory.docx`

Используй как теоретический контекст. В нём описана теория превосходства `GGA` над `GA` по количеству растущих схем.

Не нужно дословно переносить теорию в код. Нужно реализовать эксперимент, согласованный с этим документом.

### `plot_ref.py`

Это потоковый скрипт, а не функция.

Используй его как визуальный референс для heatmap-графиков:

* layout;
* axis labels;
* colorbar;
* colormap;
* figure style;
* visual convention for `theta` and `delta`.

Не копируй код механически. Перенеси стиль в модуль визуализации нового проекта.

---

## 2. Цель эксперимента

Проверить вычислительно гипотезу:

`GGA` производит больше растущих схем, чем стандартный `GA`.

Индивидуумы — бинарные строки.

Схемы — строки над алфавитом:

```text
{0, 1, *}
```

где `*` означает произвольное значение бита.

---

## 3. Параметры по умолчанию

Используй такие значения по умолчанию:

```text
chromosome_length = 10
population_size = 100
generations = 100
runs = 30
crossover_probability = 0.8

ga_mutation_probability = 0.05

gga_male_mutation_probability = 0.099
gga_female_mutation_probability = 0.001

slope_threshold = 0.0
```

Все параметры должны быть настраиваемыми через CLI.

Вероятность мутации задаётся на одного индивидуума, а не на один бит.

Если мутация сработала, нужно выбрать один случайный бит и инвертировать его.

---

## 4. Реализуй GA

Реализуй простой стандартный `GA`.

Требования:

* binary chromosomes;
* random initial population;
* roulette-wheel selection;
* if total fitness is zero, use uniform random selection;
* single-point crossover;
* one-point mutation;
* generational replacement;
* full population logging for every generation.

Для каждого индивидуума логируй:

```text
algorithm
problem
run_id
seed
generation
individual_id
genotype
fitness
```

---

## 5. Реализуй GGA

Реализуй простой `GGA`.

Требования:

* population size must be even;
* population is split into male and female halves;
* male/female balance is preserved in every generation;
* selection is performed separately within each sex;
* crossover is allowed only between male and female parents;
* offspring sex is assigned deterministically to preserve 50/50 balance;
* male offspring mutation probability = `0.099`;
* female offspring mutation probability = `0.001`;
* full population logging for every generation.

Для каждого индивидуума логируй:

```text
algorithm
problem
run_id
seed
generation
individual_id
sex
genotype
fitness
```

Поле `sex` должно принимать значения:

```text
male
female
```

Для `GA` поле `sex` можно оставлять пустым или равным `none`.

---

## 6. Тестовые задачи

Реализуй две задачи оптимизации бинарной строки длины 10.

### 6.1 OneMax

```text
fitness(x) = number of ones in x
```

### 6.2 Structured task

Реализуй `concatenated deceptive trap`.

Для длины 10 используй два блока по 5 бит.

Для каждого блока длины `k = 5`:

```text
if ones == k:
    block_score = k
else:
    block_score = k - 1 - ones
```

Общая fitness — сумма по блокам.

Для каждой задачи реализуй brute-force enumeration всех `2^10 = 1024` решений и сохрани истинный optimum в summary.

---

## 7. Schema representation

Реализуй схемы как строки длины `chromosome_length` над алфавитом:

```text
0
1
*
```

Пример:

```text
1*0**1****
```

---

## 8. Schema metrics

Для каждой схемы вычисляй:

### `order`

Количество фиксированных позиций, то есть символов, отличных от `*`.

### `defining_length`

Расстояние между первой и последней фиксированной позицией.

Если фиксированных позиций меньше двух:

```text
defining_length = 0
```

В коде используй только имена:

```text
order
defining_length
```

Не используй имена `theta` и `delta` для этих величин в коде.

Исключение: подписи на heatmap-графиках должны соответствовать `plot_ref.py`.

На heatmap:

```text
theta = order
delta = defining_length
```

В README обязательно явно напиши:

```text
In the heatmaps, theta corresponds to schema order and delta corresponds to schema defining length.
```

---

## 9. Schema counting

Не используй полный перебор всех `3^L` схем как основной алгоритм.

Для каждой генерации:

1. возьми все genotypes из population log;
2. для каждого genotype сгенерируй все compatible schemata заменой любого подмножества битов на `*`;
3. увеличь count соответствующей схемы на 1.

Для `chromosome_length = 10` один genotype даёт `2^10 = 1024` compatible schemata.

Построй временной ряд:

```text
m(H, t)
```

где:

```text
m(H, t) = number of individuals in generation t matching schema H
```

Можно использовать cache:

```text
genotype -> compatible_schemata
```

если это сохраняет читаемость.

---

## 10. Growth criterion

Используй только Theil–Sen slope.

Для каждой схемы `H` вычисли Theil–Sen slope по сырым значениям:

```text
m(H, 0), m(H, 1), ..., m(H, T)
```

Не используй:

* log transform;
* exponential fitting;
* linear regression slope;
* Spearman;
* Mann-Kendall;
* R²;
* other growth criteria.

Схема считается growing, если:

```text
theil_sen_slope(H) > slope_threshold
```

По умолчанию:

```text
slope_threshold = 0.0
```

---

## 11. Aggregation

Для каждого независимого run отдельно:

1. посчитай `m(H,t)`;
2. вычисли `theil_sen_slope(H)`;
3. классифицируй схемы как growing / non-growing;
4. сгруппируй growing schemata по паре:

```text
(order, defining_length)
```

5. получи matrix of growing schemata counts.

После этого усредни matrices по runs.

Сохрани:

* per-run matrices;
* mean matrix;
* std matrix;
* total growing schemata per run;
* mean total growing schemata;
* std total growing schemata.

Важно:

Сначала классифицируй схемы внутри каждого run.

Не усредняй `m(H,t)` по runs перед классификацией.

---

## 12. Fitness statistics

Для каждого run и поколения вычисляй fitness statistics.

### GA

* best fitness;
* mean fitness.

### GGA

Whole population:

* best fitness;
* mean fitness.

Male subpopulation:

* best fitness;
* mean fitness.

Female subpopulation:

* best fitness;
* mean fitness.

После этого усредни все curves по runs.

Сохрани mean и std.

---

## 13. Figures

Все рисунки сохраняй в `results/figures/`.

Все подписи на рисунках — на английском.

Для каждой задачи построй:

### Fitness plots

1. `GA`: mean fitness and best fitness vs generation.
2. `GGA`: whole population mean and best fitness vs generation.
3. `GGA`: male mean and best fitness vs generation.
4. `GGA`: female mean and best fitness vs generation.

Можно объединять совместимые curves на одном графике, если он остаётся читаемым.

Добавь standard deviation shading, если это не усложняет код.

### Heatmaps

Для каждой задачи построй:

1. `GA` growing schemata heatmap.
2. `GGA` growing schemata heatmap.
3. difference heatmap:

```text
GGA - GA
```

Оси heatmap подпиши как в `plot_ref.py`:

```text
theta
delta
```

Но значения должны соответствовать:

```text
theta = order
delta = defining_length
```

---

## 14. Repository structure

Создай такую структуру:

```text
.
├── README.md
├── requirements.txt
├── pyproject.toml
├── configs/
│   └── default.yaml
├── results/
│   └── .gitkeep
├── src/
│   ├── __init__.py
│   ├── config.py
│   ├── problems.py
│   ├── operators.py
│   ├── ga.py
│   ├── gga.py
│   ├── schemas.py
│   ├── schema_counting.py
│   ├── trend.py
│   ├── analysis.py
│   ├── plotting.py
│   └── io_utils.py
├── scripts/
│   └── run_experiment.py
└── tests/
    ├── test_problems.py
    ├── test_operators.py
    ├── test_schemas.py
    ├── test_trend.py
    └── test_reproducibility.py
```

Можно добавить файлы, если это действительно нужно.

Не создавай сложную архитектуру.

---

## 15. CLI

Реализуй запуск:

```bash
python scripts/run_experiment.py
```

и параметры:

```bash
python scripts/run_experiment.py \
  --problem onemax \
  --runs 30 \
  --generations 100 \
  --population-size 100 \
  --chromosome-length 10 \
  --slope-threshold 0.0
```

Поддержи также:

```bash
--problem trap
--problem all
```

По умолчанию запускай обе задачи.

---

## 16. Outputs

Сохраняй результаты в `results/`.

Минимальный набор:

```text
results/
├── logs/
│   └── population_logs.csv
├── summaries/
│   ├── optima.json
│   ├── fitness_curves.csv
│   ├── growing_schemata_summary.csv
│   └── run_summary.json
├── matrices/
│   ├── ...
└── figures/
    ├── ...
```

Форматы:

* CSV для таблиц;
* JSON для summary;
* NPZ или CSV для matrices;
* PNG для figures.

---

## 17. Tests

Добавь pytest-тесты.

Минимально проверь:

* OneMax fitness;
* trap fitness;
* brute-force optimum for both problems;
* single-point crossover preserves chromosome length;
* one-point mutation flips exactly one bit when applied;
* GA preserves population size;
* GGA preserves male/female balance;
* schema enumeration for a short chromosome;
* `order` calculation;
* `defining_length` calculation;
* Theil–Sen slope for increasing, decreasing, and constant sequences;
* reproducibility with fixed seed.

---

## 18. README

README пиши на английском языке.

README должен содержать:

* project goal;
* GA description;
* GGA description;
* benchmark problems;
* schema notation;
* definitions of `order` and `defining_length`;
* note that heatmap labels `theta` and `delta` correspond to `order` and `defining_length`;
* Theil–Sen growth criterion;
* default parameters;
* installation instructions;
* run commands;
* output description;
* assumptions and limitations.

---

## 19. Implementation constraints

Используй:

```text
Python 3.11+
numpy
pandas
matplotlib
scipy
pyyaml
pytest
```

Используй `scipy.stats.theilslopes` или собственную короткую реализацию Theil–Sen.

Не добавляй тяжёлые зависимости.

Не добавляй ML frameworks.

Не добавляй notebook как основной pipeline.

---

## 20. Definition of done

Перед завершением:

1. Убедись, что проект запускается командой:

```bash
pip install -r requirements.txt
python scripts/run_experiment.py
```

2. Запусти тесты:

```bash
pytest
```

3. В финальном ответе на русском языке кратко напиши:

* какие файлы созданы;
* как запустить эксперимент;
* как запустить тесты;
* какие ограничения остались, если они есть.

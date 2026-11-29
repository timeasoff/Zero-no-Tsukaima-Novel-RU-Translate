# pair_translates

Сырые языковые данные, выровненные **по смысловым блокам**.

```text
pair_translates/
├── ja/  en/  ru/       # vNN-chYY.md, блоки разделены `<!-- block: N -->`
└── _report/
    ├── merged/         # трёхъязычное зеркало (JA / EN / RU / ED_RU)
    └── blocks/         # карта Block_ID → индексы абзацев
```

Блок №N — одна и та же микросцена во всех языках; число и границы абзацев
внутри блока могут не совпадать. Содержание ED_RU бери по JA.

Создаётся командой `python tools/normalize.py --volume NN`, зеркало обновляется
`python scripts/update_merged.py`. Вручную файлы здесь редактировать не нужно:
рабочий текст живёт в `output/chapters/`.

Пути заданы переменными в `tools/paths.py` (`PAIR_TRANSLATES_ROOT`, `MERGED_ROOT`).

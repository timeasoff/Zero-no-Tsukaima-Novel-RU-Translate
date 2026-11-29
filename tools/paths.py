#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Единый источник путей проекта.

Все скрипты берут пути отсюда, а не из хардкоженных строк. Значение любого
пути можно переопределить переменной окружения — это нужно, например, если
исходники или ассеты лежат вне репозитория.

Переменные окружения (необязательные):

    NOVEL_ROOT            корень проекта
    NOVEL_SOURCE_ROOT     папка source/ (исходники и изображения)
    NOVEL_SOURCE_TEXT     исходные файлы томов (NN-ja.epub, NN-en.pdf, NN-ru.docx)
    NOVEL_SOURCE_IMAGES   извлечённые изображения (vNN/)
    NOVEL_BOOK_ASSETS     ручные ассеты книги (prefaces/, styles/, frames/)
    NOVEL_TRANSLATION     рабочая папка перевода (translation/)
    NOVEL_AINOVEL_EDIT    то же, старое имя переменной (для совместимости)
    NOVEL_SKILLS          скиллы агента (.agents/skills/ в корне репозитория)
    NOVEL_PAIRS           выгрузки «output ↔ JA» (reports/pairs/)
"""

import os
from pathlib import Path


def _env_path(name, default):
    """Путь из окружения; относительный — относительно корня проекта."""

    value = os.environ.get(name)
    if not value:
        return default

    path = Path(value).expanduser()
    return path if path.is_absolute() else (PROJECT_ROOT / path)


# Корень проекта: tools/ лежит непосредственно внутри него.
PROJECT_ROOT = Path(__file__).resolve().parent.parent
PROJECT_ROOT = _env_path("NOVEL_ROOT", PROJECT_ROOT)

# Исходники томов и извлечённые из PDF изображения.
SOURCE_ROOT = _env_path("NOVEL_SOURCE_ROOT", PROJECT_ROOT / "source")
SOURCE_TEXT_ROOT = _env_path("NOVEL_SOURCE_TEXT", SOURCE_ROOT / "text")
SOURCE_IMAGES_ROOT = _env_path("NOVEL_SOURCE_IMAGES", SOURCE_ROOT / "images")

# Ручные ассеты книги: предисловия, Typst-стили, рамки/орнаменты.
BOOK_ASSETS_ROOT = _env_path("NOVEL_BOOK_ASSETS", PROJECT_ROOT / "book_assets")
PREFACES_ROOT = BOOK_ASSETS_ROOT / "prefaces"
STYLES_ROOT = BOOK_ASSETS_ROOT / "styles"
FRAMES_ROOT = BOOK_ASSETS_ROOT / "frames"

# Рабочая директория перевода и результаты.
# Старое имя env-переменной оставлено как fallback.
TRANSLATION_ROOT = _env_path(
    "NOVEL_TRANSLATION",
    _env_path("NOVEL_AINOVEL_EDIT", PROJECT_ROOT / "translation"),
)
AINOVEL_EDIT_ROOT = TRANSLATION_ROOT  # обратная совместимость импортов

# Рабочий результат: только отредактированные главы и склеенные тома.
MARKDOWN_DIR = TRANSLATION_ROOT / "output"
CHAPTERS_DIR = MARKDOWN_DIR / "chapters"
MERGE_DIR = MARKDOWN_DIR / "merge"

# Языковые блоки (JA/EN/RU) и их трёхъязычное зеркало.
PAIR_TRANSLATES_ROOT = TRANSLATION_ROOT / "pair_translates"
MERGED_ROOT = PAIR_TRANSLATES_ROOT / "_report" / "merged"

# Скиллы агента лежат в корне репозитория, рядом с translation/.
SKILLS_ROOT = _env_path("NOVEL_SKILLS", PROJECT_ROOT / ".agents" / "skills")

# Отчёты/журналы/реестр вынесены из output/ на уровень translation/.
REPORTS_ROOT = TRANSLATION_ROOT / "reports"
AUDIT_ROOT = REPORTS_ROOT / "_audit"
PREFILTER_ROOT = AUDIT_ROOT / "_prefilter"
LOG_ROOT = REPORTS_ROOT / "_log"
DISPATCH_ROOT = REPORTS_ROOT / "_dispatch"
PAIRS_ROOT = _env_path("NOVEL_PAIRS", REPORTS_ROOT / "pairs")


def frame_relpath(name):
    """Путь к файлу из FRAMES_ROOT для Typst (от корня проекта).

    Typst работает в песочнице с корнем = корень проекта, поэтому абсолютные
    пути и выход за корень (``..``) недопустимы: ассеты должны лежать внутри
    PROJECT_ROOT.
    """

    return Path(
        os.path.relpath(FRAMES_ROOT / name, PROJECT_ROOT)
    ).as_posix()

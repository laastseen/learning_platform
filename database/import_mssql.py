"""Импорт данных из дампа SQL Server (lerning.sql) в SQLite.

Парсит INSERT [dbo].[table] (...) VALUES (...) и заливает в нашу SQLite-схему.
Запуск:
    python -m database.import_mssql "C:\\path\\to\\lerning.sql"
Если путь не указан, ищет lerning.sql рядом с проектом и в Downloads.
"""

import re
import sqlite3
import sys
from pathlib import Path

DB_DIR = Path(__file__).resolve().parent
SCHEMA_PATH = DB_DIR / 'schema.sql'
DEFAULT_DB_PATH = DB_DIR / 'learning_platform.db'

# Таблицы, которых нет в нашей SQLite-схеме — пропускаем
SKIP_TABLES = {'TableEditedHistory'}

# Порядок вставки с учётом внешних ключей
TABLE_ORDER = [
    'difficulty_levels', 'categories', 'progress_types', 'question_types',
    'achievements', 'users', 'admins', 'articles', 'tests',
    'test_questions', 'question_options', 'coding_challenges',
    'learning_progress', 'test_results', 'user_answers',
    'user_achievements', 'user_avatars',
]

INSERT_RE = re.compile(
    r'INSERT\s+\[dbo\]\.\[(?P<table>\w+)\]\s*\((?P<cols>[^)]*)\)\s*VALUES\s*',
    re.IGNORECASE,
)


def _normalize_datetime(s: str) -> str:
    s = s.replace('T', ' ').strip()
    if '.' in s:
        s = s.split('.')[0]
    return s


def parse_values(text: str, start: int):
    """Парсит один кортеж VALUES, начиная с '(' в позиции start.
    Возвращает (список_значений, индекс_после_закрывающей_скобки)."""
    i = start
    n = len(text)
    while i < n and text[i] != '(':
        i += 1
    i += 1  # пропускаем '('
    values = []

    while i < n:
        while i < n and text[i] in ' \t\r\n':
            i += 1
        ch = text[i]

        if ch == ')':
            i += 1
            break

        if ch == ',':
            i += 1
            continue

        # Строка N'...' или '...'
        if ch == 'N' and i + 1 < n and text[i + 1] == "'":
            i += 2
            val, i = _read_string(text, i)
            values.append(val)
            continue
        if ch == "'":
            i += 1
            val, i = _read_string(text, i)
            values.append(val)
            continue

        # CAST(N'...' AS DateTime2/Date/...)
        if text[i:i + 5].upper() == 'CAST(':
            depth = 0
            j = i
            inner = ''
            while j < n:
                if text[j] == '(':
                    depth += 1
                elif text[j] == ')':
                    depth -= 1
                    if depth == 0:
                        j += 1
                        break
                j += 1
            cast_expr = text[i:j]
            m = re.search(r"N'((?:[^']|'')*)'", cast_expr)
            if m:
                values.append(_normalize_datetime(m.group(1).replace("''", "'")))
            else:
                values.append(None)
            i = j
            continue

        # varbinary 0x...
        if text[i:i + 2] == '0x' or text[i:i + 2] == '0X':
            j = i + 2
            while j < n and text[j] in '0123456789abcdefABCDEF':
                j += 1
            hex_str = text[i + 2:j]
            try:
                values.append(sqlite3.Binary(bytes.fromhex(hex_str)))
            except ValueError:
                values.append(None)
            i = j
            continue

        # NULL
        if text[i:i + 4].upper() == 'NULL':
            values.append(None)
            i += 4
            continue

        # Число / прочий литерал до , или )
        j = i
        while j < n and text[j] not in ',)':
            j += 1
        token = text[i:j].strip()
        if re.fullmatch(r'-?\d+', token):
            values.append(int(token))
        elif re.fullmatch(r'-?\d+\.\d+', token):
            values.append(float(token))
        else:
            values.append(token)
        i = j

    return values, i


def _read_string(text: str, i: int):
    """Читает содержимое строки после открывающей кавычки. i указывает на первый символ содержимого."""
    n = len(text)
    chars = []
    while i < n:
        ch = text[i]
        if ch == "'":
            if i + 1 < n and text[i + 1] == "'":
                chars.append("'")
                i += 2
                continue
            i += 1
            break
        chars.append(ch)
        i += 1
    return ''.join(chars), i


def parse_dump(text: str):
    """Возвращает dict: table -> list of (columns, values)."""
    data = {}
    for m in INSERT_RE.finditer(text):
        table = m.group('table')
        cols = [c.strip().strip('[]') for c in m.group('cols').split(',')]
        values, _ = parse_values(text, m.end())
        data.setdefault(table, []).append((cols, values))
    return data


def _read_text(dump_path: Path) -> str:
    raw = dump_path.read_bytes()
    if raw[:2] in (b'\xff\xfe', b'\xfe\xff'):
        return raw.decode('utf-16')
    if raw[:3] == b'\xef\xbb\xbf':
        return raw.decode('utf-8-sig')
    # Эвристика: много нулевых байтов => UTF-16 без BOM
    if raw[:4000].count(0) > 100:
        try:
            return raw.decode('utf-16-le')
        except UnicodeDecodeError:
            pass
    for enc in ('utf-8', 'cp1251'):
        try:
            return raw.decode(enc)
        except UnicodeDecodeError:
            continue
    return raw.decode('utf-8', errors='replace')


def import_dump(dump_path: Path, db_path: Path = DEFAULT_DB_PATH):
    text = _read_text(dump_path)
    data = parse_dump(text)

    if db_path.exists():
        db_path.unlink()

    conn = sqlite3.connect(db_path)
    conn.execute('PRAGMA foreign_keys = OFF')
    conn.executescript(SCHEMA_PATH.read_text(encoding='utf-8'))

    cur = conn.cursor()
    counts = {}
    ordered = TABLE_ORDER + [t for t in data if t not in TABLE_ORDER and t not in SKIP_TABLES]

    for table in ordered:
        if table in SKIP_TABLES or table not in data:
            continue
        for cols, values in data[table]:
            placeholders = ', '.join('?' * len(values))
            col_list = ', '.join(cols)
            try:
                cur.execute(
                    f'INSERT INTO {table} ({col_list}) VALUES ({placeholders})',
                    values,
                )
                counts[table] = counts.get(table, 0) + 1
            except sqlite3.Error as e:
                print(f'  ! {table}: {e} -> {values[:2]}')

    conn.commit()
    conn.close()
    return counts


def _find_dump():
    candidates = [
        DB_DIR.parent / 'lerning.sql',
        Path.home() / 'Downloads' / 'lerning.sql',
    ]
    for c in candidates:
        if c.exists():
            return c
    return None


if __name__ == '__main__':
    if len(sys.argv) > 1:
        dump = Path(sys.argv[1])
    else:
        dump = _find_dump()

    if not dump or not dump.exists():
        print('ERROR: dump file not found. Usage: python -m database.import_mssql <path-to-lerning.sql>')
        sys.exit(1)

    print(f'Importing from: {dump}')
    counts = import_dump(dump)
    for table in TABLE_ORDER:
        if table in counts:
            print(f'  {table}: {counts[table]}')
    print(f'OK: imported {sum(counts.values())} rows into {DEFAULT_DB_PATH}')

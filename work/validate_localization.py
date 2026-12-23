#!/usr/bin/env python3
"""Проверка ресурсов локализации Tessera: полнота ru, плейсхолдеры, ссылки R.string/R.plurals."""
import glob, os, re, sys
import xml.etree.ElementTree as ET

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "tessera-linux")
RES = os.path.join(ROOT, "app", "src", "main", "res")
SRC = os.path.join(ROOT, "app", "src", "main", "java")


def load(locale):
    items, errors = {}, []
    for path in sorted(glob.glob(os.path.join(RES, locale, "strings*.xml"))):
        try:
            root = ET.parse(path).getroot()
        except Exception as exc:
            errors.append(f"{path}: {exc}")
            continue
        for el in root:
            if el.tag == "string":
                value = el.text or ""
            elif el.tag == "plurals":
                value = {q.get("quantity"): (q.text or "") for q in el}
            else:
                continue
            name = el.get("name")
            if name in items:
                errors.append(f"дубль ключа {name} в {locale} ({os.path.basename(path)})")
            items[name] = value
    return items, errors


PLACEHOLDER = re.compile(r"%(?:\d+\$)?[sd]|%\d+")


def placeholders(value):
    return set(PLACEHOLDER.findall(value))


def main():
    en, errors = load("values")
    ru, more = load("values-ru")
    errors += more
    for name in sorted(set(en) - set(ru)):
        errors.append(f"нет русского перевода: {name}")
    for name in sorted(set(ru) - set(en)):
        errors.append(f"лишний русский ключ: {name}")
    for name in sorted(set(en) & set(ru)):
        a, b = en[name], ru[name]
        if isinstance(a, dict) != isinstance(b, dict):
            errors.append(f"{name}: string/plurals не совпадают")
            continue
        if isinstance(a, dict):
            ru_ok = set(b) <= {"one", "few", "many", "other"} and set(b) >= {"one", "few", "many", "other"}
            if not ru_ok:
                errors.append(f"{name}: формы множественного числа {sorted(a)} != {sorted(b)}")
            base = next(iter(a.values()))
            for q, text in b.items():
                if placeholders(text) != placeholders(base):
                    errors.append(f"{name}[{q}]: плейсхолдеры {placeholders(text)} != {placeholders(base)}")
        elif placeholders(a) != placeholders(b):
            errors.append(f"{name}: плейсхолдеры {placeholders(a)} != {placeholders(b)}")
    # все ссылки из Kotlin должны существовать в values
    for path in glob.glob(os.path.join(SRC, "**", "*.kt"), recursive=True):
        text = open(path, encoding="utf-8").read()
        for kind in ("string", "plurals"):
            for name in set(re.findall(r"R\." + kind + r"\.(\w+)", text)):
                if name not in en:
                    errors.append(f"{os.path.relpath(path, ROOT)}: R.{kind}.{name} не найден в ресурсах")
    print(f"keys: en={len(en)}, ru={len(ru)}")
    if errors:
        print("\n".join(errors))
        sys.exit(1)
    print("OK")


if __name__ == "__main__":
    main()

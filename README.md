# Перевод Tessera

Проект для перевода [Tessera](https://github.com/daryan044/tessera-linux) на русский язык:
интерфейс приложения, описание в магазинах, README и документация.

**Статус:** каркас проекта создан, перевод ещё не начат.

## Что такое Tessera

Tessera (`com.daryan.tessera`) — Android-приложение, которое запускает полноценный Linux
(Debian, Flathub, графические приложения) на телефоне через PRoot или chroot. Автор —
Daryan Kamaran Karim, лицензия GPL-3.0-or-later, Android 7+.

Полезные ссылки:

- репозиторий: <https://github.com/daryan044/tessera-linux>
- сайт: <https://daryandev.me/tessera-linux/>
- релизы: <https://github.com/daryan044/tessera-linux/releases>

## Снимок исходников

В `upstream/tessera-linux/` лежит неизменённый снимок upstream-репозитория:

- ветка `main`, коммит `feb7c75bfc2e2ab3492385faff11972f25f29257` («Release 0.9.0», 13.12.2026);
- `versionName = "0.9.0"`, `versionCode = 20`;
- подмодуль `third_party/termux-x11` в снимок не входит.

Этот каталог — справочный источник. Правки в него вносить не нужно.

## Структура проекта

```text
перевод tessera/
├── README.md              # этот файл
├── AGENTS.md              # правила и памятка для агента OpenCode
├── glossary.md            # глоссарий терминов (черновик)
├── upstream/
│   └── tessera-linux/     # снимок исходников Tessera 0.9.0 (main @ feb7c75)
└── translation/
    └── ru/                # готовые переводы и заготовки (README, fastlane, docs)
```

## Что предстоит перевести

| Область | Где в upstream | Объём | Приоритет |
|---|---|---|---|
| README | `README.md` (~37 КБ, ~630 строк) | большой | 1 |
| Описание для магазинов | `fastlane/metadata/android/en-US/` (`title.txt`, `short_description.txt`, `full_description.txt`, `changelogs/*.txt`) | средний | 2 |
| Интерфейс приложения | `app/src/main/res/values/strings.xml` + строки в коде Kotlin/Compose | очень большой | 3 |
| Документация | `docs/index.html`, `docs/*.md`, `app/src/main/assets/claude/TESSERA.md` | средний | 4 |

Замечания по локализации в upstream (на момент снимка):

- ресурсы приложения есть только в `app/src/main/res/values/strings.xml` (название приложения,
  подписи виджетов); других локалей нет;
- основная часть интерфейса — жёстко зашитые строки в Kotlin (Jetpack Compose), в пакете `ui`
  около 257 вызовов `Text("…")`; для перевода интерфейса потребуется вынести строки в ресурсы
  или сделать аналог `Loc.kt`;
- был закрытый без слияния PR #72 «Add Simplified Chinese localization» —
  <https://github.com/daryan044/tessera-linux/pull/72>. Подход из него можно использовать как
  образец для русской локализации;
- issue #34 «Apps are starting with the wrong locale» (открыт) касается локали Linux-приложений
  внутри контейнера (`GuestLocale.kt`), а не перевода самого приложения.

## План работы

1. Утвердить глоссарий (`glossary.md`) и стиль перевода.
2. Перевести `README.md` → `translation/ru/README.ru.md`.
3. Подготовить метаданные для F-Droid/fastlane: `translation/ru/fastlane/metadata/android/ru-RU/`.
4. Обсудить с автором формат локализации интерфейса (ресурсы Android или подход из PR #72)
   и подготовить строки для `ru`.
5. При необходимости перевести документацию (`docs/`).
6. Проверить сборку и прислать изменения в upstream отдельным PR.

## Правила

Кратко — в `AGENTS.md`. Основное: переводы кладём в `translation/ru/`, исходный снимок в
`upstream/` не трогаем, термины — по глоссарию, разметку и ссылки сохраняем.

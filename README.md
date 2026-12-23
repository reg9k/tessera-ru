# Перевод Tessera

Проект для перевода [Tessera](https://github.com/daryan044/tessera-linux) на русский язык:
интерфейс приложения, описание в магазинах, README и документация.

**Статус:** глоссарий, README и метаданные F-Droid (`ru-RU`) готовы. Интерфейс Compose, строки
ресурсов Termux:X11/Lorie и пользовательские строки вне UI (enum-метки, статусы ViewModel,
контейнеров и Магазина, встроенные приложения) локализованы — 1433 ключа EN/RU. Собрана отдельная
подписанная сборка `Tessera-0.9.0-ru.apk` (`com.daryan.tessera.ru`, ставится рядом с оригиналом).
Не переведены намеренно технические команды/логи/диагностика для ИИ и не обновлялись JVM-тесты с
английскими ожиданиями.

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

## Готовые переводы

- `translation/ru/README.ru.md` — перевод `upstream/tessera-linux/README.md`;
- `translation/ru/fastlane/metadata/android/ru-RU/title.txt` — название;
- `translation/ru/fastlane/metadata/android/ru-RU/short_description.txt` — краткое описание;
- `translation/ru/fastlane/metadata/android/ru-RU/full_description.txt` — полное описание;
- `translation/ru/fastlane/metadata/android/ru-RU/changelogs/20.txt`, `19.txt`, `18.txt` —
  списки изменений трёх последних версий (0.9.0, 0.8.0, 0.7.0).

## Проверка сборки на arm64

Пробная `assembleDebug` собрана на aarch64 Debian (PRoot, без root) — `app-debug.apk`, 30,9 МБ,
`versionName 0.9.0`, `versionCode 20`.

Что понадобилось:

- JDK 17 (Corretto, aarch64), Gradle 9.8.1 из wrapper, Android SDK: `platforms;android-34`,
  `platforms;android-37.0`, `build-tools;36.0.0` и `37.0.0`;
- arm64-сборки `aapt2`, `aidl`, `zipalign` (static-сборка android-sdk-tools 37.0.0) и
  `-Pandroid.aapt2FromMavenOverride=<путь к arm64 aapt2>`;
- заглушка `git` для `lorie/version.gradle` (в окружении нет git);
- нативные библиотеки и ассеты взяты из официального APK 0.9.0, поэтому NDK/CMake не
  использовались, а в рабочей копии `lorie/build.gradle` заменено `compileSdkVersion` на
  `compileSdk` (требование AGP 9.4);
- `app/build.gradle.kts` рабочей копии: убраны `ndkVersion` и `externalNativeBuild`.

Для полноценной сборки из исходников по-прежнему нужны NDK 29 под x86_64 (или совместимая
arm64-альтернатива) и `termux-x11` с подмодулями.

### Локализованная сборка рядом с оригиналом

- `Tessera-0.9.0-ru.apk` в корне проекта: `applicationId = com.daryan.tessera.ru`, метка
  `Tessera RU`, подписан ключом `work/keystore/tessera-ru.jks` (локальный тестовый ключ,
  пароли — в `work/tessera-linux/keystore.properties`). Ставится рядом с оригинальной Tessera.
- Интерфейс: 1433 ключа в `values`/`values-ru`, все Compose-экраны (`ui/*.kt`), ресурсы и
  Java-строки Termux:X11/Lorie, сообщения/статусы ViewModel, контейнеров, Магазина, встроенные
  приложения из `assets/apps/*.json`. Ход работы — в `work/LOCALIZATION.md`.

## План работы

1. [x] Утвердить глоссарий (`glossary.md`) и стиль перевода.
2. [x] Перевести `README.md` → `translation/ru/README.ru.md`.
3. [x] Подготовить метаданные для F-Droid/fastlane: `translation/ru/fastlane/metadata/android/ru-RU/`
   (свежие changelog — 0.9.0, 0.8.0, 0.7.0).
4. [ ] Обсудить с автором формат локализации интерфейса (ресурсы Android или подход из PR #72)
   и подготовить строки для `ru`; проверить сборку APK (пробная arm64-сборка уже проходит,
   см. выше).
5. [ ] При необходимости перевести документацию (`docs/`).
6. [ ] Прислать изменения в upstream отдельным PR.

## Правила

Кратко — в `AGENTS.md`. Основное: переводы кладём в `translation/ru/`, исходный снимок в
`upstream/` не трогаем, термины — по глоссарию, разметку и ссылки сохраняем.

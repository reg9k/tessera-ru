# Локализация Tessera на русский — статус

Рабочая копия: `work/tessera-linux/` (upstream не трогаем).
Инструменты сборки: `/tmp/opencode/tools/` (JDK, SDK, arm64 aapt2, build-tools).
Сборка из рабочей копии (на общем хранилище Android нужен `sh`, не `./`):

```sh
cd work/tessera-linux
JAVA_HOME=/tmp/opencode/tools/jdk \
ANDROID_HOME=/tmp/opencode/tools/sdk \
GRADLE_USER_HOME=/tmp/opencode/gradle-home \
PATH=/tmp/opencode/tools/bin:$JAVA_HOME/bin:$PATH \
sh gradlew :app:assembleDebug --console=plain --no-configuration-cache --no-daemon \
  -Pandroid.aapt2FromMavenOverride=/tmp/opencode/tools/build-tools-arm64/build-tools/aapt2
```

## Отдельная сборка рядом с оригиналом

- `applicationId = "com.daryan.tessera.ru"`, метка приложения `Tessera RU` (manifest placeholder `appLabel`).
- Ключ: `work/keystore/tessera-ru.jks` (alias `tessera-ru`, пароли в `work/tessera-linux/keystore.properties`); это локальный тестовый ключ, не для публикации.
- Собирать `assembleRelease` (подписывается ключом из `keystore.properties`), итоговый APK кладём в корень проекта.

## Сделано

- `app/src/main/res/values-ru/strings.xml` — базовые строки (`app_name`, виджеты, `action_*`, `about_*`, `update_*`, `intro_*`).
- `app/src/main/res/xml/locales_config.xml` + `android:localeConfig` в манифесте.
- `ui/AboutScreen.kt`, `ui/UpdateDialog.kt`, `ui/IntroScreen.kt` переведены на ресурсы.
- `ui/ConfirmButton.kt`, `ui/TerminalScreen.kt` — «Sure?», «Back», «Stop» переведены; общие ключи `action_stop`, `confirm_sure`.
- Разметка виджетов (`widget_running.xml`, `widget_stats.xml`) и `android:label` у `OpenInLinux` в манифесте — на ресурсах (`widget_running_empty`, `widget_stats_*`, `open_in_linux_label`).
- `GameControls.kt`, `Trackpad.kt` — `strings_input.xml` / `values-ru/strings_input.xml` (клавиши Jump/Run/Fire, подписи тачпада и подсказка).
- Проверочная сборка после базовых правок: успешно (05:35).

## Итог

- UI-локализация: 1022 ключа, валидатор `work/validate_localization.py` — OK; ревью перевода выполнено, критичные замечания исправлены.
- `assembleDebug` и `assembleRelease`: BUILD SUCCESSFUL.
- Финальный APK: `Tessera-0.9.0-ru.apk` в корне проекта; `com.daryan.tessera.ru`, `Tessera RU`, подписан `work/keystore/tessera-ru.jks` (v2-подпись).
- Осталось (не входит в текущий APK): динамические строки вне UI — enum-метки и статусы `LauncherViewModel`, `HomeLayout`, `Appearance`, `X11Window`, `FileBrowser`, `ConfigFiles`, `SessionManager`, `StoreCatalog`, `InstallQueue`, `PcInput`, `RootfsInstaller`, `Droidspaces`, `LinuxNotifications` и др.; описания `assets/apps/*.json`; тесты с английскими ожиданиями. Их стоит делать следующим этапом с отдельным ревью и сборкой.

## Правила батчей

- Субагент правит только свои Kotlin-файлы и создаёт только свою пару `values/strings_<батч>.xml` + `values-ru/strings_<батч>.xml`.
- Базовые `values/strings.xml`, `values-ru/strings.xml`, `work/LOCALIZATION.md`, `upstream/` не трогаем.
- Ключи — с префиксом батча; проверять отсутствие коллизий с базой.
- В Compose `stringResource(R.string.…)`; в колбэках/не-Compсе — `context.getString` или заранее вычисленная строка; для списков — `@StringRes Int`.
- Счётчики — `<plurals>` + `pluralStringResource`; шаблоны — позиционные `%1$s`, `%1$d`.
- Код, команды, пути, идентификаторы и URL не переводим; комментарии не трогаем.
- Gradle запускает только координатор после завершения волны.

## Батчи

| Батч | Статус | Файлы Kotlin | Ресурсы | Префиксы |
|---|---|---|---|---|
| A | готово (субагент) | `SettingsScreen.kt`, `GraphicsFixesDialog.kt`, `ExecDialog.kt` | `strings_settings.xml` | `settings_`, `gfx_`, `exec_` — 95 записей |
| B | готово (субагент) | `AppSheet.kt`, `HomeCustomize.kt`, `HomeWidgets.kt`, `SideMenu.kt` | `strings_home.xml` | `appsheet_`, `homecust_`, `homewidgets_`, `sidemenu_` — 89 записей |
| C | готово (субагент) | `StoreScreen.kt`, `InstallsScreen.kt`, `InstallQueueUi.kt` | `strings_store.xml` | `store_`, `installs_`, `installqueue_` — 67 записей |
| D | готово (субагент) | `SetupScreen.kt` | `strings_setup.xml` | `setup_` — 84 записи |
| E | готово (субагент) | `FilesScreen.kt`, `ConfigEditor.kt`, `ConfigForms.kt` | `strings_files.xml` | `files_`, `configeditor_`, `configforms_` — 167 записей |
| F | готово (субагент) | `TaskManager.kt`, `SessionsScreen.kt`, `PcTrackpadScreen.kt`, `ShortcutDialog.kt` | `strings_tasks.xml` | `taskmanager_`, `sessions_`, `pctrackpad_`, `shortcut_` — 93 записи |
| G | готово (субагент) | `LauncherApp.kt`, `AppsScreen.kt`, `OpenWithSheet.kt`, `PermissionEditor.kt` | `strings_launcher.xml` | `launcher_`, `apps_`, `openwith_`, `permissions_` — 171 запись |
| H | готово (субагент) | `DesktopShell.kt`, `X11Overlay.kt` (`Icons.kt` без пользовательских строк) | `strings_desktop.xml` | `desktop_`, `x11overlay_` — 134 записи |
| I | запланирован | сервисы, контейнеры, уведомления, `assets/` | по подкаталогам | `sku_`, `container_`, `assets_`… |
| J | готово (субагент) | строки Termux:X11/Lorie | `lorie/.../values-ru/strings.xml`, `arrays.xml` + `lorie_ui_` в Java | 107 строк, 3 массива, 10 Java-ключей (LoriePreferences, LorieApp, KeyInterceptor, TermuxX11ExtraKeys) |

Аудит кандидатов в `ui/`: `work/audit-ui-strings.md` (1168 литералов; не все они пользовательские — проверять по контексту).

## Волна 2 — строки вне UI (в работе)

Инфраструктура: `AppStrings` (`AppStrings.get(R.string.…, args…)` / `AppStrings.plural(R.plurals.…, count, args…)`) — позволяет локализовать геттеры/сообщения в не-UI коде без изменения сигнатур и UI-файлов.

| Батч | Статус | Файлы | Ресурсы | Префиксы |
|---|---|---|---|---|
| K | в работе | `HomeLayout.kt`, `container/Appearance.kt`, `X11Window.kt` | `strings_models.xml` | `homesort_`, `homeiconsize_`, `widgetkind_`, `colormode_`, `x11win_` |
| L | в работе | `LauncherViewModel.kt`, `LauncherApplication.kt`, `ContainerService.kt`, `MainActivity.kt`, `TerminalActivity.kt`, `Shortcuts.kt`, `Updates.kt`, `config/ConfigModels.kt` (+ встроенные `assets/apps/*.json` в `loadApps`) | `strings_vm.xml` | `vm_`, `app_`, `svc_`, `shortcuts_`, `updates_`, `cfgmodel_`, `assetapp_` |
| N | в работе | `files/GuestFiles.kt`, `files/FileBrowser.kt`, `files/SharedIn.kt` | `strings_files_service.xml` | `guestfiles_`, `filebrowser_`, `sharedin_` |
| O | в работе | `container/DesktopFiles.kt`, `ConfigFiles.kt`, `ThemeFiles.kt`, `LinuxThemes.kt`, `ThemeDaemon.kt`, `Diagnostics.kt` | `strings_cont1.xml` | `deskfiles_`, `configfiles_`, `themefiles_`, `linuxthemes_`, `themediag_`, `diagnostics_` |
| P1 | в работе | `container/Droidspaces.kt`, `RootfsInstaller.kt`, `Flatpak.kt`, `LinuxBackup.kt` | `strings_cont2.xml` | `droidspaces_`, `rootfs_`, `flatpak_`, `linuxbackup_` |
| P2 | в работе | `container/LinuxMedia.kt`, `SessionManager.kt`, `LinuxNotifications.kt`, `AndroidHandoff.kt` | `strings_cont3.xml` | `linuxmedia_`, `sessionmgr_`, `linuxnotif_`, `handoff_` |
| M | в работе | `store/InstallQueue.kt`, `StoreRegistry.kt`, `MissingPackages.kt`, `Dep11.kt`, `SystemApps.kt`, `DesktopEntry.kt`, `StoreCatalog.kt`, `FlathubCatalog.kt`, `Screenshots.kt`, `Tar.kt` | `strings_store_service.xml` | `installq_`, `storereg_`, `missingpkg_`, `storecat_`, `dep11_`, `sysapps_`, `deskentry_`, `flathubcat_`, `screenshots_`, `tar_` |
| Q1 | в работе | `input/BtHidSink.kt`, `PcInput.kt`, `UsbHidSink.kt`, `container/PhoneAdb.kt`, `GuestShell.kt`, `ChrootBackend.kt`, `DroidspacesBackend.kt`, `ProotBackend.kt`, `ContainerBackend.kt` | `strings_input_service.xml` | `bthid_`, `pcinput_`, `usbhid_`, `phoneadb_`, `guestshell_`, `chroot_`, `droidbackend_`, `prootbackend_`, `containerbackend_` |
| Q2 | в работе | `container/OciRegistry.kt`, `WindowReports.kt`, `GpuDriver.kt`, `AppImages.kt`, `OptBundle.kt`, `X11Server.kt`, `WindowWatcher.kt`, `MicPipe.kt`, `FlatpakSkeleton.kt`, `ProcessTree.kt`, `ProcessMonitor.kt`, `PhantomLimit.kt`, `HostDns.kt`, `StaleLocks.kt`, `HostDevices.kt`, `AudioPipe.kt`, `UsbBridge.kt`, `HostProbe.kt`, `GuestLocale.kt`, `PermissionManifest.kt`, `widgets/WidgetStats.kt`, `widgets/PhoneWidgets.kt` | `strings_misc.xml` | `oci_`, `winreports_`, `gpudriver_`, `appimages_`, `optbundle_`, `x11srv_`, `winwatch_`, `micpipe_`, `fpskel_`, `proctree_`, `procmon_`, `phantom_`, `hostdns_`, `stale_`, `hostdev_`, `audiopipe_`, `usbbridge_`, `hostprobe_`, `guestlocale_`, `widgetstats_`, `permmanifest_` |
| S | в работе | оставшиеся Java-строки Lorie (`MainActivity`, `TouchInputHandler`, `ExtraKeysInfo`, `CmdEntryPoint`, `LorieView`, `ExtraKeyButton`, `ExtraKeysConstants`, `InputEventSender`, `SamsungDexUtils`, `LoriePreferences`, `LorieApp` и др.) | `lorie/.../values/strings.xml` + `values-ru/strings.xml` (`lorie_ui_*`) | `lorie_ui_` |

### Волна 2 — итог

Все батчи K, L, M, N, O, P1, P2, Q1, Q2, S завершены (субагенты). Валидатор: `keys: en=1433, ru=1433`, `OK`.

- Добавлен `AppStrings` (`AppStrings.get`/`AppStrings.plural`) и инициализация в `LauncherApplication.onCreate`.
- Enum-метки `HomeSort`, `HomeIconSize`, `WidgetKind`, `ColorMode`, `BackendMode`, `UsbState`, `TouchMode`, `BackAction`, `TitleBars`, `FileSort`, `EndReason` — вычисляемые локализованные getter-ы.
- Локализованы сообщения/статусы ViewModel, `ContainerService`, `Shortcuts`, `Updates`, `TerminalActivity`; 8 встроенных приложений из `assets/apps` (name/description/category в `loadApps`).
- `store/*`, `files/*`, контейнерные сервисы, `DesktopFiles`, `ConfigFiles`, `ThemeFiles`, `LinuxThemes`, `OciRegistry`, `GpuDriver`, `AppImages`, `X11Server`, `PermissionManifest`, `WidgetStats`, `PhoneWidgets` и др.
- Lorie: `values-ru/strings.xml`, `values-ru/arrays.xml`, Java-строки `lorie_ui_*` (включая фикс системного тайм-аута экрана).
- Осознанно не переведены: shell/Python-команды и скрипты, пути, package id, preference-ключи, intent action, сырой вывод утилит и логи, технические значения, имена продуктов.
- `assembleDebug` после волны 2: BUILD SUCCESSFUL (7 мин 15 с); `assembleRelease`: BUILD SUCCESSFUL (8 мин 43 с), APK `Tessera-0.9.0-ru.apk` обновлён.
- Остаётся: JVM-тесты с английскими ожиданиями (не входят в APK); намеренно не переводились shell/Python-команды и скрипты, пути, package id, preference/intent-ключи, сырой вывод утилит, логи, диагностика для ИИ, технические значения и имена продуктов.
- Ревью второй волны завершено, замечания исправлены: разделены entries/values для списков Lorie (`displayResolutionVariantsEntries`, `displayFilteringVariantsEntries`, `forceOrientationEntries`, `ekbarPositionEntries`, `userActionsEntries`, `userActionsVolume*Entries`, `userActionsMediaKeyEntries`), обновлены `preferences.xml` и `LoriePreferences.setNoActionOptionText`; поправлены `svc_installing`/`svc_removing`, `installqueue_verb_*`, `vm_job_missing_title`, `launcher_needs_missing`, `launcher_looking_missing`, `guestshell_check_failed`, `rootfs_ptrace_refused`, `missingpkg_python_module`, `installq_status_signal_filter`, `linuxbackup_backing_up` и формулировки Lorie.
- Финальная release-сборка после правок ревью: BUILD SUCCESSFUL (5 мин 44 с); APK пересобран и проверен (`Verifies`, v2-подпись, `com.daryan.tessera.ru`). SHA-256: `170e472c5b48e8a4bba28953da5b1d50b3989a0084ada340cecf48445b0cdc0c`.

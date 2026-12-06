# anyget

<table>
<tr>
<td width="50%" valign="top">

**English**

**One entry, many downloaders.**

A small local orchestrator that sits on top of existing open-source download tools (`yt-dlp`, `kineripper`, …) and picks the right one for the link you paste — so you don't have to know which tool handles which site, or wade through their install guides.

```
anyget which "https://…/some/link"   # show the routing plan, download nothing
anyget get   "https://…/some/link"   # download via the best suited tool
anyget doctor                         # what's installed, what's missing
anyget ui                             # local web UI: paste a link, download — opens in your browser
```

> The web UI (`anyget ui`) listens on **127.0.0.1 only** — it is invisible from the network. First launch of the packaged binary takes a few seconds (it unpacks itself); subsequent CLI calls are faster.

## Principles

- **Local only.** No server, no account, no telemetry. Everything runs on your machine; if you delete it, nothing remains anywhere else.
- **White-list registry.** Only curated, well-known open-source tools are routed to. anyget itself breaks no protection — it dispatches to tools you (or it) install, each under its own license.
- **Full disclosure.** See [MANIFEST.md](MANIFEST.md) for the exact composition of the package and everything it may fetch on first run.
- **Unsigned builds.** We don't pay for code-signing certificates. Your OS will warn about an unknown publisher; right-click → *Open* is the documented workaround. See MANIFEST.md for why.

## Status

Early experiment: CLI skeleton, two backends (`yt-dlp`, `kineripper`). The verification tail (integrity check of downloaded files) is on the roadmap — see `ROADMAP` notes in MANIFEST.md.

## Install

**Recommended: platform installer** — download from [Releases](https://github.com/mikhailigorevic-blip/anyget/releases), double-click, done. `anyget` ends up in your PATH:

- **Windows**: `anyget-setup-v*-windows-x86_64.exe` — Next → Next → Finish (check "Add to PATH"); open a **new** terminal afterwards
- **macOS**: `anyget-setup-v*-macos-arm64.pkg` — double-click; unsigned, so if macOS shows *"Apple could not verify…"*: right-click the `.pkg` → *Open*, or run `xattr -d com.apple.quarantine ~/Downloads/anyget-setup-*.pkg` once. Installs the `anyget` command to `/usr/local/bin` **and a real anyget.app into /Applications** — double-click the icon for the web UI (first launch: right-click → *Open* once). Terminal works too: `anyget ui`.
- **Linux (Debian/Ubuntu/Mint)**: `anyget_*_amd64.deb` or `anyget_*_arm64.deb` — `sudo apt install ./anyget_*.deb`

**Raw single binary** (portable, no installer, no Python required):

```bash
# macOS (Apple Silicon): download anyget-v*-macos-arm64, then:
chmod +x anyget-v*-macos-arm64
xattr -d com.apple.quarantine anyget-v*-macos-arm64   # unsigned build — see MANIFEST.md
./anyget-v*-macos-arm64 doctor

# Linux: chmod +x the downloaded file and run it
# Windows: download anyget-v*-windows-x86_64.exe and run it
```
Every release artifact ships with a `.sha256` checksum file.

**From source: pipx** (isolated environment, binary on PATH, works on macOS / Linux / Windows):

```bash
# get pipx once:
brew install pipx            # macOS
sudo apt install pipx        # Debian/Ubuntu
py -m pip install --user pipx   # Windows (Python from python.org)

# then install anyget straight from GitHub — no clone needed:
pipx install git+https://github.com/mikhailigorevic-blip/anyget.git
anyget doctor
```

**Fallback: plain venv** (nothing but Python 3.10+ required):

```bash
git clone https://github.com/mikhailigorevic-blip/anyget.git
cd anyget
python3 -m venv .venv
source .venv/bin/activate      # Windows: .venv\Scripts\activate
python3 -m pip install .
anyget doctor
```

> **Honest note:** this still assumes a Python-capable machine. Truly simple, single-binary builds (download → double-click, no Python at all) are on the roadmap — see [MANIFEST.md](MANIFEST.md). Until then, the instructions above are the least painful universal path we can honestly offer.

</td>
<td width="50%" valign="top">

**Русский**

**Один вход — много загрузчиков.**

Небольшой локальный оркестратор поверх существующих Open Source-инструментов загрузки (`yt-dlp`, `kineripper`, …): сам выбирает подходящий под вставленную ссылку — чтобы не помнить, какой инструмент какой сайт умеет, и не разбираться в их инструкциях по установке.

```
anyget which "https://…/какая-то/ссылка"   # показать план маршрутизации, ничего не качая
anyget get   "https://…/какая-то/ссылка"   # скачать лучшим подходящим инструментом
anyget doctor                                # что установлено, чего не хватает
anyget ui                                    # локальный web-UI: вставь ссылку — откроется в браузере
```

> Web-UI (`anyget ui`) слушает **только 127.0.0.1** — из сети он не виден. Первый запуск упакованного бинарника занимает несколько секунд (он распаковывает себя); дальше быстрее.

## Принципы

- **Только локально.** Ни сервера, ни аккаунтов, ни телеметрии. Всё работает на вашей машине; удалили — нигде ничего не осталось.
- **Белый список.** Маршрутизация только на курируемые известные Open Source-инструменты. Сам anyget никаких защит не обходит — он лишь вызывает инструменты, установленные у вас, каждый под своей лицензией.
- **Полное раскрытие состава.** Точный состав пакета и всё, что может быть подтянуто при первом запуске, — в [MANIFEST.md](MANIFEST.md).
- **Неподписанные сборки.** Мы не покупаем сертификаты подписи кода. ОС предупредит о неизвестном издателе; правый клик → «Открыть» — задокументированное решение. Почему так — в MANIFEST.md.

## Статус

Ранний эксперимент: скелет CLI, два бекенда (`yt-dlp`, `kineripper`). Слой проверки целостности скачанного — в планах, см. ROADMAP в MANIFEST.md.

## Установка

**Рекомендуется: установщик для вашей системы** — скачай со страницы [Releases](https://github.com/mikhailigorevic-blip/anyget/releases), двойной клик — и всё. `anyget` оказывается в PATH:

- **Windows**: `anyget-setup-v*-windows-x86_64.exe` — «Далее» → «Далее» → «Готово» (отметь «Add to PATH»); после установки открой **новый** терминал
- **macOS**: `anyget-setup-v*-macos-arm64.pkg` — двойной клик; сборка не подписана, и если macOS выдаст «Apple не удалось подтвердить…»: правый клик по `.pkg` → «Открыть», либо один раз выполнить `xattr -d com.apple.quarantine ~/Downloads/anyget-setup-*.pkg`. Ставит команду `anyget` в `/usr/local/bin` **и настоящую иконку anyget.app в «Программы»** — двойной клик по иконке открывает web-UI (первый запуск: правый клик → «Открыть»). Терминал тоже работает: `anyget ui`.
- **Linux (Debian/Ubuntu/Mint)**: `anyget_*_amd64.deb` или `anyget_*_arm64.deb` — `sudo apt install ./anyget_*.deb`

**Голый бинарник** (портативный вариант без установщика, Python не нужен):

```bash
# macOS (Apple Silicon): скачай anyget-v*-macos-arm64, затем:
chmod +x anyget-v*-macos-arm64
xattr -d com.apple.quarantine anyget-v*-macos-arm64   # сборка не подписана — см. MANIFEST.md
./anyget-v*-macos-arm64 doctor

# Linux: chmod +x скачанный файл и запусти
# Windows: скачай anyget-v*-windows-x86_64.exe и запусти
```
К каждому артефакту релиза приложен файл контрольной суммы `.sha256`.

**Из исходников: pipx** (изолированное окружение, команда в PATH, работает на macOS / Linux / Windows):

```bash
# поставить pipx один раз:
brew install pipx            # macOS
sudo apt install pipx        # Debian/Ubuntu
py -m pip install --user pipx   # Windows (Python с python.org)

# затем установить anyget прямо с GitHub — клонировать не нужно:
pipx install git+https://github.com/mikhailigorevic-blip/anyget.git
anyget doctor
```

**Запасной путь: обычный venv** (нужен только Python 3.10+):

```bash
git clone https://github.com/mikhailigorevic-blip/anyget.git
cd anyget
python3 -m venv .venv
source .venv/bin/activate      # Windows: .venv\Scripts\activate
python3 -m pip install .
anyget doctor
```

> **Честная оговорка:** пока предполагается машина с Python. По-настоящему простые сборки одним бинарником (скачал → двойной клик, без Python вообще) — в планах, см. [MANIFEST.md](MANIFEST.md). До тех пор инструкции выше — наименее болезненный универсальный путь, который мы можем честно обещать.

</td>
</tr>
</table>

## Translations

README is maintained in English and Russian. Community translations (中文, Español, …) are welcome as separate files (`README.zh.md`, …) — please translate from the English version and open a PR. Please don't ship machine translations: native readers can tell, and trust is our only currency.

---

License: MIT (anyget itself). Each routed backend keeps its own license — see MANIFEST.md.

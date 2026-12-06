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
```

## Principles

- **Local only.** No server, no account, no telemetry. Everything runs on your machine; if you delete it, nothing remains anywhere else.
- **White-list registry.** Only curated, well-known open-source tools are routed to. anyget itself breaks no protection — it dispatches to tools you (or it) install, each under its own license.
- **Full disclosure.** See [MANIFEST.md](MANIFEST.md) for the exact composition of the package and everything it may fetch on first run.
- **Unsigned builds.** We don't pay for code-signing certificates. Your OS will warn about an unknown publisher; right-click → *Open* is the documented workaround. See MANIFEST.md for why.

## Status

Early experiment: CLI skeleton, two backends (`yt-dlp`, `kineripper`). The verification tail (integrity check of downloaded files) is on the roadmap — see `ROADMAP` notes in MANIFEST.md.

## Install

Requires Python 3.10+:

```bash
git clone https://github.com/mikhailigorevic-blip/anyget.git
cd anyget
pip install .
anyget doctor
```

</td>
<td width="50%" valign="top">

**Русский**

**Один вход — много загрузчиков.**

Небольшой локальный оркестратор поверх существующих Open Source-инструментов загрузки (`yt-dlp`, `kineripper`, …): сам выбирает подходящий под вставленную ссылку — чтобы не помнить, какой инструмент какой сайт умеет, и не разбираться в их инструкциях по установке.

```
anyget which "https://…/какая-то/ссылка"   # показать план маршрутизации, ничего не качая
anyget get   "https://…/какая-то/ссылка"   # скачать лучшим подходящим инструментом
anyget doctor                                # что установлено, чего не хватает
```

## Принципы

- **Только локально.** Ни сервера, ни аккаунтов, ни телеметрии. Всё работает на вашей машине; удалили — нигде ничего не осталось.
- **Белый список.** Маршрутизация только на курируемые известные Open Source-инструменты. Сам anyget никаких защит не обходит — он лишь вызывает инструменты, установленные у вас, каждый под своей лицензией.
- **Полное раскрытие состава.** Точный состав пакета и всё, что может быть подтянуто при первом запуске, — в [MANIFEST.md](MANIFEST.md).
- **Неподписанные сборки.** Мы не покупаем сертификаты подписи кода. ОС предупредит о неизвестном издателе; правый клик → «Открыть» — задокументированное решение. Почему так — в MANIFEST.md.

## Статус

Ранний эксперимент: скелет CLI, два бекенда (`yt-dlp`, `kineripper`). Слой проверки целостности скачанного — в планах, см. ROADMAP в MANIFEST.md.

## Установка

Нужен Python 3.10+:

```bash
git clone https://github.com/mikhailigorevic-blip/anyget.git
cd anyget
pip install .
anyget doctor
```

</td>
</tr>
</table>

## Translations

README is maintained in English and Russian. Community translations (中文, Español, …) are welcome as separate files (`README.zh.md`, …) — please translate from the English version and open a PR. Please don't ship machine translations: native readers can tell, and trust is our only currency.

---

License: MIT (anyget itself). Each routed backend keeps its own license — see MANIFEST.md.

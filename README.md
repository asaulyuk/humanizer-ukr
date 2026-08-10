# humanizer-ukr

An agent skill that strips AI writing patterns out of Ukrainian text.

## Why this isn't just a translation

Point the English [humanizer](https://github.com/blader/humanizer) at Ukrainian prose and it finds almost nothing. It's looking for *delve*, *tapestry*, em dashes, and "not just X, but Y", and none of those are how AI writing fails in Ukrainian.

The failure mode here is different in kind. Models are trained mostly on English and Russian, so Ukrainian output comes out carrying two foreign layers at once:

- **English syntax underneath.** Rigid subject-verb-object order, possessive pronouns in every slot where Ukrainian drops them, analytic comparatives (`більш ефективний` where a person writes `ефективніший`), Title Case headings that Ukrainian orthography doesn't even have.
- **Russian vocabulary on top.** `на протязі`, `приймати участь`, `існуючий`, `по питанню`.
- **Soviet clerical register that nobody asked for.** `слід зазначити, що`, `даний`, `здійснювати`. Models reach for it even when you asked for a casual tone.

A paragraph can be grammatically flawless and still get clocked as machine-written by a native speaker inside one sentence. Grammar checkers won't catch any of this, because none of it is a grammar error.

## Two layers

| Layer | What it catches |
|---|---|
| **Part I, Ukrainian-specific** (1-18) | суржик, calques from Russian and English, активні дієприкметники, канцелярит, розщеплений присудок, prepositional government, кличний відмінок, Ukrainian punctuation, invisible Unicode, register drift |
| **Part II, universal** (19-37) | significance inflation, promotional tone, rule of three, negative parallelisms, marker vocabulary, false ranges, emoji, chatbot artifacts |

Part I is the reason this repo exists and it runs first, so the model hunts for суржик and кальки before it starts trimming rule-of-three. Part II is adapted from Wikipedia's "Signs of AI writing" and re-exampled in Ukrainian rather than translated.

## Three rules that run backwards

Porting the English skill directly would damage correct Ukrainian. These cases are inverted on purpose:

**Тире stays.** The English skill bans em dashes as one of the most reliable AI tells. In Ukrainian, `Київ — столиця України` is mandatory grammar, and ranges like `2020–2024` are standard typography. The skill removes decorative dashes and protects grammatical ones.

**Straight quotes are the tell, not curly ones.** English guidance converts `“…”` to `"…"`. Ukrainian norm is «ялинки», so the rule points the other way.

**Forms on -но/-то are native.** `Документ підписано` looks like a passive to a rule written for English and is nothing of the sort. It's ordinary Ukrainian, and a careless pass will "fix" it into a Russian-style passive.

Over-correction is this skill's main failure mode, which is why a whole section is devoted to what to leave alone.

## Install

Clone straight into your skills directory:

```bash
git clone https://github.com/asaulyuk/humanizer-ukr ~/.claude/skills/humanizer-ukr
```

As a Claude Code plugin:

```bash
/plugin marketplace add asaulyuk/humanizer-ukr
```

Via the Skills CLI:

```bash
npx skills add asaulyuk/humanizer-ukr --global
```

Or copy `SKILL.md` into whatever skills directory your agent reads. The `references/` folder is optional.

## Use

```
Очисти цей текст від ознак ШІ: [текст]
```

Point it at a file and it rewrites in place:

```
/humanizer-ukr path/to/file.md
```

Give it a sample of your own writing and it matches your habits instead of imposing a house style:

```
Прибери ознаки ШІ. Ось зразок мого письма: [зразок]
```

English prompts work too. "Humanize this Ukrainian text" triggers it fine.

## What it won't touch

Plenty of correct Ukrainian looks suspicious to a rule written for English. The skill is told to leave these alone:

- Impersonal forms on **-но/-то** (`ухвалено`, `зроблено`). Native, not calqued.
- **Тире between subject and predicate.** Required by the rules of orthography.
- **Ranges without spaces** (`2020–2024`). Standard typography.
- **Галицький, закарпатський, and diaspora variants.** Regional norms, not mistakes to be flattened into Kyiv standard.
- **Vocabulary that reads as archaic** (`позаяк`, `наразі`, `відтак`, `либонь`). Living language.
- **Deliberate суржик** in dialogue, humour, or quoted speech. That's a device.
- **Anglicisms in technical writing** (`деплой`, `мердж`, `пайплайн`). Often the only working term in the field.

There's also a hard rule against invention: no fact, name, number, date, or citation may appear in the rewrite that wasn't in the source. Swapping a vague claim for a specific one is a defect, not an improvement, if the specific came from nowhere.

## Patterns

### Part I, Ukrainian-specific

| № | Pattern |
|---|---|
| 1 | Русизми й суржикова лексика |
| 2 | Кальковані звороти й фразеологія |
| 3 | Активні дієприкметники на -ючий / -ший |
| 4 | Канцелярит і радянське діловодство |
| 5 | Розщеплений присудок і віддієслівні іменники |
| 6 | Хибне керування: «по» та інші прийменники |
| 7 | Пасив на -ся замість активу та форм на -но / -то |
| 8 | «Являється», «є» замість нульової зв'язки й тире |
| 9 | Аналітичні ступені порівняння |
| 10 | Надлишкові займенники |
| 11 | Жорсткий порядок слів і втрачена тема-рема |
| 12 | Втрачений кличний відмінок |
| 13 | Українська пунктуація: тире, лапки, апостроф |
| 14 | Невидимі символи й гомогліфи |
| 15 | Однорідний «безпечний» регістр |
| 16 | Фемінітиви й рід |
| 17 | Числа, дати, одиниці |
| 18 | Непослідовні англіцизми |

### Part II, universal

| № | Pattern |
|---|---|
| 19 | Роздування значущості й спадку |
| 20 | Рекламний тон |
| 21 | Поверхові дієприслівникові «аналізи» |
| 22 | Розмиті посилання на авторитет |
| 23 | Розділ «виклики та перспективи» |
| 24 | Слова-маркери ШІ |
| 25 | Заперечні паралелізми |
| 26 | Правило трьох |
| 27 | Синонімічна карусель |
| 28 | Хибні діапазони |
| 29 | Надмірний жирний шрифт і списки з заголовками |
| 30 | Заголовки в англійському Title Case |
| 31 | Емодзі |
| 32 | Артефакти чат-бота й сервільний тон |
| 33 | Дисклеймери про межу знань |
| 34 | Слова-паразити й надмірне хеджування |
| 35 | Пафосний позитивний фінал |
| 36 | Анонси, риторичні зачини й фальшива відвертість |
| 37 | Афористичні формули |

Pattern names stay in Ukrainian because that's the language the skill file is written in, and renaming them here would just create two vocabularies for the same list.

## Repo layout

- `SKILL.md` is the skill and the source of truth. Everything else is packaging.
- `references/slovnyk-zamin.md` is an extended replacement dictionary, read when present. The skill works without it.
- `references/doslidzhennia.md` is the research Part I was built from.
- `scripts/validate-package.py` checks metadata sync and pattern numbering. It also runs pattern 14 against this repo's own prose and fails the build on invisible Unicode or Latin/Cyrillic homoglyphs, which caught two homoglyphs in the first draft of `SKILL.md`.

## Version history

- **1.0.0**: first release. 37 patterns across two layers, 18 Ukrainian-specific and 19 universal. Protected-forms section covering -но/-то, regional variants, and deliberate суржик. Replacement dictionary and research notes under `references/`.

## Credits

The universal layer and the package layout come from [blader/humanizer](https://github.com/blader/humanizer) by Siqi Chen, MIT licensed. Part II ultimately traces back to [Wikipedia:Signs of AI writing](https://en.wikipedia.org/wiki/Wikipedia:Signs_of_AI_writing), maintained by WikiProject AI Cleanup.

The Ukrainian layer is built on the research in `references/doslidzhennia.md` plus standard sources on культура мови. Ministry of Digital Transformation glossary term for what this cleans up: **ШІ-слоп**.

MIT. See `LICENSE`.

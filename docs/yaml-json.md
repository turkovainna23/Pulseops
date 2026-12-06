# YAML and JSON

[English](#english) · [Українська](#українська)

---

## English

### Linting YAML

Every YAML file in the repository is checked with `yamllint` using the rules in [`.yamllint`](../.yamllint).

```bash
yamllint file.yml        # exit code 0 = clean, 1 = errors
```

Output format: `line:column  level  message  (rule)`.

| Finding | Meaning | Fix |
|---------|---------|-----|
| `wrong indentation: expected 6 but found 4` | List items must be indented under their key | Indent `- item` two spaces deeper than the key |
| `syntax error: expected <block end>` | Sibling keys are not aligned | Put sibling keys in the same column |
| `truthy value should be one of [false, true]` | `yes`, `no`, `on`, `off` are parsed as booleans | Use `true`/`false`, or quote the string |
| `missing document start "---"` | The file has no document marker | Start the file with `---` |

Rules of thumb: spaces only (never tabs), two spaces per level.

### Working with JSON (jq)

```bash
jq . file.json                                  # pretty-print
jq -r '.checks[].url' file.json                 # raw values, one per line
jq '.checks[] | select(.code != 200)' file.json # keep only failing checks
curl -s <url> | jq '{name, private}'            # pick fields from an API response
```

---

## Українська

### Лінтинг YAML

Кожен YAML-файл у репозиторії перевіряється `yamllint` за правилами з [`.yamllint`](../.yamllint).

```bash
yamllint file.yml        # код виходу 0 = чисто, 1 = помилки
```

Формат виводу: `рядок:колонка  рівень  повідомлення  (правило)`.

| Знахідка | Що означає | Як виправити |
|----------|------------|--------------|
| `wrong indentation: expected 6 but found 4` | Елементи списку мають бути з відступом відносно ключа | Зсунь `- item` на два пробіли глибше за ключ |
| `syntax error: expected <block end>` | Сусідні ключі не вирівняні | Став сусідні ключі в одну колонку |
| `truthy value should be one of [false, true]` | `yes`, `no`, `on`, `off` читаються як булеві значення | Використовуй `true`/`false` або візьми рядок у лапки |
| `missing document start "---"` | У файлі немає маркера документа | Почни файл із `---` |

Практичні правила: лише пробіли (ніколи табуляція), два пробіли на рівень.

### Робота з JSON (jq)

```bash
jq . file.json                                  # гарне форматування
jq -r '.checks[].url' file.json                 # значення без лапок, по одному в рядку
jq '.checks[] | select(.code != 200)' file.json # лише невдалі перевірки
curl -s <url> | jq '{name, private}'            # вибрати поля з відповіді API
```
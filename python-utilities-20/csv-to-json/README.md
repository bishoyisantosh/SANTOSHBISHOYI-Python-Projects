# Csv To Json

Convert CSV with unique headers to a JSON array. Values remain strings.

## Run locally

Use Python 3.10 or newer. No packages to install.

```sh
python main.py --demo
```

For your own data, save the input as `input.txt` and run `python main.py < input.txt` in Bash or Windows Command Prompt.

### Sample input

```text
item,qty
Pen,5
```

### Output

```text
[
  {
    "item": "Pen",
    "qty": "5"
  }
]
```

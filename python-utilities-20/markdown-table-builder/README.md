# Markdown Table Builder

Convert rectangular CSV into a Markdown table using the first row as headings.

## Run locally

Use Python 3.10 or newer. No packages to install.

```sh
python main.py --demo
```

For your own data, save the input as `input.txt` and run `python main.py < input.txt` in Bash or Windows Command Prompt.

### Sample input

```text
Item,Qty
Pen,5
```

### Output

```text
| Item | Qty |
| --- | --- |
| Pen | 5 |
```

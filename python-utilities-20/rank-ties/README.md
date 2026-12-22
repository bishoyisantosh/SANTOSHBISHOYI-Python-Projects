# Rank Ties

Rank integer scores in input order. Equal scores share a rank and leave a gap.

## Run locally

Use Python 3.10 or newer. No packages to install.

```sh
python main.py --demo
```

For your own data, save the input as `input.txt` and run `python main.py < input.txt` in Bash or Windows Command Prompt.

### Sample input

```text
90 80 90 75
```

### Output

```text
[1, 3, 1, 4]
```

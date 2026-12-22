# Indent Checker

Report nonblank line numbers with tabs in indentation or leading spaces not divisible by four.

## Run locally

Use Python 3.10 or newer. No packages to install.

```sh
python main.py --demo
```

For your own data, save the input as `input.txt` and run `python main.py < input.txt` in Bash or Windows Command Prompt.

### Sample input

```text
abc
   def
```

### Output

```text
[2]
```

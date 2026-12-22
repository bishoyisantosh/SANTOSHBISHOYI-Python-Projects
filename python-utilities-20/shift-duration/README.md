# Shift Duration

Calculate elapsed minutes between two 24-hour times. Earlier end times mean overnight shifts. Equal times give zero.

## Run locally

Use Python 3.10 or newer. No packages to install.

```sh
python main.py --demo
```

For your own data, save the input as `input.txt` and run `python main.py < input.txt` in Bash or Windows Command Prompt.

### Sample input

```text
22:00
06:00
```

### Output

```text
480
```

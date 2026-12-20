# Query Parameter Parser

Parse sample URL query data safely offline.

Python 3, standard library only. Run from this folder with a JSON array of arguments. Use short valid sample inputs.

```sh
python3 main.py '["name=Lab&level=9"]'
```

Expected JSON: `{"name":["Lab"],"level":["9"]}`.

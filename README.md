# Cat Out of Office

> I am out of office until my human returns; for urgent matters, shake the treat bag and prepare to be ignored.

That single sentence is the whole entry. Running the program prints it
and also saves it as `entry.txt` in the output folder you choose.

## Running it

```bash
OUTPUT_DIR=/tmp/out-cat-ooo python3 main.py
```

If `OUTPUT_DIR` is not set, the program looks at `MAKEFUN_OUTPUT_DIR`
next, and otherwise falls back to `/output`. It uses only the Python
standard library and always produces exactly the same line.

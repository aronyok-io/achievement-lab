# Achievement Lab

Small command-line tools that work on local files with Python 3.11 or later. No packages to install.

## Format JSON

```sh
python3 jsonfmt.py --sort-keys examples/settings.json
```

Omit the file argument to read from standard input. The tool writes formatted JSON to standard output and exits with status 1 when input cannot be read or parsed. It does not edit the input file.

## Run tests

```sh
python3 -m unittest discover -s tests -v
```

# Dev File Tools

Small command-line tools that work on local files with Python 3.11 or later. No packages to install.

## Format JSON

```sh
python3 jsonfmt.py --sort-keys examples/settings.json
```

Omit the file argument to read from standard input. The tool writes formatted JSON to standard output and exits with status 1 when input cannot be read or parsed. It preserves numeric literals, including their precision and exponent notation. It does not edit the input file.

## Verify file integrity

```sh
python3 sha256file.py examples/abc.txt
python3 sha256file.py examples/abc.txt --expect ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad
```

Supply a digest from a trusted source. A mismatch or unreadable input exits with status 1. A malformed expected digest exits with status 2.

## Run tests

```sh
python3 -m unittest discover -s tests -v
```

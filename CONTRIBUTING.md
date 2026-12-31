# Contributing

## Tests

```sh
python3 -m unittest discover -s tests
```

The tests check the study against its own files: every line quoted in the documents and in the
result image is in the output of a run, every run folder is listed in [Results](docs/results.md),
every local link resolves, no published file holds a local path or account details, and
[feed.py](study/feed.py) writes the published bug reports again from the published devdrop
results. They need no emulator, no network and no model.

## Contributing

Changes reach `main` only through pull requests.

1. Fork the repository and create a branch.
2. Make the change, then run `python3 -m unittest discover -s tests`.
3. Open a pull request against `main`. CI runs the tests on Linux, macOS and Windows with Python 3.9 and
   3.13. Pull requests are merged with a merge commit.

The output of a run is published as it was written, apart from the path shortening described in
[Method](docs/method.md). A new run goes in a new folder with its own entry in Results, and a run
that did not work is kept.

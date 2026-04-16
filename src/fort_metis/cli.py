# SPDX-License-Identifier: GPL-3.0-or-later

import typer
from fort_metis._version import __version__, __commit_id__

app = typer.Typer()


@app.command()
def version():
    print(f"metis version {__version__}\nSHA:{__commit_id__}")


if __name__ == "__main__":
    app()

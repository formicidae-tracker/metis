# SPDX-License-Identifier: GPL-3.0-or-later

import typer
from fort_metis import __version__

app = typer.Typer()


@app.command()
def version():
    print(f"metis version {__version__}")


if __name__ == "__main__":
    app()

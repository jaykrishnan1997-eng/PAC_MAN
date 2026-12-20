import typer
import json
import zipfile

whlPath = 'mazegenerator'
app = typer.Typer()

def _load_config(config_filepath):
    


@app.command()
def run(config_filepath: str = typer.Argument("config.json")):
    config = _load_config(config_filepath)

if __name__ == "__main__":
    app()

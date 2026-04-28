import typer
from environs import Env

typer_app = typer.Typer()

env = Env()
env.read_env()  # read .env file, if it exists


def callback():
    """
    Bali App entry 4.0 style
    """


def entry(application):
    """Bali application CLI entry
    """
    pass

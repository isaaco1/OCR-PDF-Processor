from src.gui.app import run_app
from src.utils.settings import load_settings


def main():
    settings = load_settings()
    run_app(settings)


if __name__ == "__main__":
    main()

from pathlib import Path
from typing import Any
import yaml


def get_project_root() -> Path:
    """Находит корень проекта по наличию файла pyproject.toml."""
    current = Path(__file__).resolve()
    for parent in current.parents:
        if (parent / "pyproject.toml").exists():
            return parent
    return Path.cwd()


PROJECT_ROOT = get_project_root()


def load_config(path: str | Path | None = None) -> dict[str, Any]:
    """Читает YAML-файл конфигурации. По умолчанию ищет config.yaml в корне проекта."""
    config_path = Path(path) if path is not None else PROJECT_ROOT / "config.yaml"

    if not config_path.exists():
        raise FileNotFoundError(f"Файл конфигурации не найден: {config_path.resolve()}")

    with config_path.open("r", encoding="utf-8") as file:
        config = yaml.safe_load(file)

    if not isinstance(config, dict):
        raise ValueError(f"Ожидался словарь в конфиге, получено: {type(config).__name__}")

    return config

"""Office Station automation package."""

__all__ = ["main", "spreadsheet"]


def __getattr__(name: str):  # pragma: no cover - small convenience shim
    if name == "main":
        from .main import main as _main

        return _main
    if name == "spreadsheet":
        from . import spreadsheet as _spreadsheet

        return _spreadsheet
    raise AttributeError(name)

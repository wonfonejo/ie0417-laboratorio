from pathlib import Path
import sys

# Ruta al repositorio original de python-control
PROJECT_PATH = (
    Path(__file__).resolve().parents[3]
    / "ie0417-proyectos"
    / "python-control"
)

sys.path.insert(0, str(PROJECT_PATH))


project = "python-control"
copyright = "2026"
author = "Julián Brenes"
release = "commit a7754794"


extensions = [
    "sphinx.ext.autodoc",
    "sphinx.ext.autosummary",
    "sphinx.ext.viewcode",
    "numpydoc",
]

autosummary_generate = True

autodoc_default_options = {
    "members": True,
    "undoc-members": False,
    "show-inheritance": True,
}

numpydoc_show_class_members = False

templates_path = ["_templates"]
exclude_patterns = []

html_theme = "furo"

html_static_path = ["_static"]
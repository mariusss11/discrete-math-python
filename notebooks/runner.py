"""Small helpers for running the lab scripts from Jupyter notebooks.

Most lab scripts read their data with ``input()``. Inside a notebook that is
awkward, so :func:`run` lets you hand the answers over in advance:

    run("lab-01/ex3.py", ["531"])

Leave ``inputs`` out (or pass ``None``) to type the answers yourself in
Jupyter's input box.

The script runs inside the notebook kernel. That means matplotlib plots show
up inline and files the script writes end up next to the script, the same as
when you run ``python ex5.py`` from inside the lab folder.
"""

import builtins
import contextlib
import importlib.util
import os
import runpy
import subprocess
import sys
from pathlib import Path

# Repository root (the folder that contains lab-01, lab-02, lab-03, ...)
ROOT = Path(__file__).resolve().parent.parent


def script_path(rel_path):
    """Return the absolute path of a script given relative to the repo root."""
    path = (ROOT / rel_path).resolve()
    if not path.exists():
        raise FileNotFoundError(f"Script not found: {path}")
    return path


@contextlib.contextmanager
def _patched_input(inputs):
    """Temporarily swap ``input()`` for one that returns pre-made answers."""
    if inputs is None:
        yield
        return

    if isinstance(inputs, str):
        inputs = inputs.splitlines()
    queue = [str(item) for item in inputs]
    original_input = builtins.input

    def fake_input(prompt=""):
        if not queue:
            raise RuntimeError(
                f"The script asked for more input than was provided "
                f"(prompt: {prompt!r}). Add more values to `inputs`."
            )
        value = queue.pop(0)
        # Print the value as if someone had typed it in a terminal
        print(f"{prompt}{value}" if prompt else f"> {value}")
        return value

    builtins.input = fake_input
    try:
        yield
    finally:
        builtins.input = original_input


@contextlib.contextmanager
def _inside_script_dir(path):
    """Use the script's folder as cwd and put it on sys.path while it runs."""
    old_cwd = os.getcwd()
    old_sys_path = list(sys.path)
    os.chdir(path.parent)
    sys.path.insert(0, str(path.parent))
    try:
        yield
    finally:
        os.chdir(old_cwd)
        sys.path[:] = old_sys_path


def run(rel_path, inputs=None):
    """Run a lab script as ``__main__``.

    Parameters
    ----------
    rel_path : str
        Script path relative to the repo root, e.g. ``"lab-02/ex4.py"``.
    inputs : list[str] | str | None
        Answers for the script's ``input()`` calls, in order. A multi-line
        string is split into lines. ``None`` means you type them yourself.
    """
    path = script_path(rel_path)
    print(f"--- running {rel_path} ---")
    with _inside_script_dir(path), _patched_input(inputs):
        try:
            runpy.run_path(str(path), run_name="__main__")
        except SystemExit:
            # Some scripts call exit(); don't let that kill the kernel cell
            pass


def load_module(rel_path, name=None):
    """Import a script as a module without running its ``main()``.

    Use this only for scripts that guard their entry point with
    ``if __name__ == "__main__":`` (for example lab-02/ex2.py to ex5.py and
    the mastermind bonus). Scripts without that guard would start running.
    """
    path = script_path(rel_path)
    name = name or f"{path.parent.name.replace('-', '_')}_{path.stem}"
    with _inside_script_dir(path):
        spec = importlib.util.spec_from_file_location(name, path)
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
    return module


def launch(rel_path):
    """Start a script in its own Python process (good for Tkinter GUIs).

    The notebook stays usable while the window is open.
    """
    path = script_path(rel_path)
    process = subprocess.Popen([sys.executable, str(path)], cwd=path.parent)
    print(f"Started {rel_path} (pid {process.pid}). Close its window when done.")
    return process

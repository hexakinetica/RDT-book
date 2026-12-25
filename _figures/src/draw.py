"""Draws the figures of the book: python draw.py [--png FOLDER] [name ...]

Without names, all of them. The PDFs land in _figures/, next to this folder.
Needs Python with numpy, scipy and matplotlib.
"""
import argparse
import inspect

import charts
import diagrams
import style

FIGURES = {name: f for module in (diagrams, charts) for name, f in inspect.getmembers(module, inspect.isfunction)
           if f.__module__ == module.__name__ and not name.startswith("_")}

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("names", nargs="*", metavar="name", help=", ".join(FIGURES))
    parser.add_argument("--png", metavar="FOLDER", help="also write PNG previews to this folder")
    args = parser.parse_args()
    for name in args.names or FIGURES:
        style.save(FIGURES[name](), name, args.png)
        print(name)

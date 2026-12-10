#!/bin/sh
# Build the nightrider paper: generate appendices from the result files, then Markdown -> LaTeX -> PDF.
set -e
cd "$(dirname "$0")"
python3 make_appendices.py
python3 make_figure.py > /dev/null
pandoc nightriders_full.md -s -o nightriders.tex
tectonic -X compile nightriders.tex

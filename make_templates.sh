# Usage: for i in $(seq 1 12); do bash make_templates.sh $i; done

Y=$(date +%Y)

echo "from aocd.models import Puzzle" >> day$1.py
echo "from collections import defaultdict" >> day$1.py
echo "import logging" >> day$1.py
echo "import re" >> day$1.py
echo "import sys" >> day$1.py
echo "" >> day$1.py
echo "logging.basicConfig(level=logging.DEBUG)" >> day$1.py
echo "" >> day$1.py
echo "puzzle = Puzzle(year=${Y}, day=$1)" >> day$1.py
echo "" >> day$1.py
echo "TEST = False" >> day$1.py
echo "if TEST:" >> day$1.py
echo "    lines = puzzle.examples[0].input_data.splitlines()" >> day$1.py
echo "else:" >> day$1.py
echo "    lines = puzzle.input_data.splitlines()" >> day$1.py
echo "" >> day$1.py
echo "#..." >> day$1.py
echo "" >> day$1.py
echo "# if not TEST:" >> day$1.py
echo "#     puzzle.answer_a = 10" >> day$1.py

echo "Files set up. Now go get the session cookie from the browser"
echo "and export AOC_SESSION=<cookie>"

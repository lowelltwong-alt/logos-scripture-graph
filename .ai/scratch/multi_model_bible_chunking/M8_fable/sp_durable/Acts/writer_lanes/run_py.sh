#!/usr/bin/env bash
# Runs ONE Python script file for an Acts lane, with the settings the brief asks for. It refuses everything that is not a script
# file (-c, a lone -, a missing name, a missing file), says so, and runs nothing.   usage: bash run_py.sh FILE.py [arguments]
case "${1:-}" in
  *.py) ;;
  *) echo "REFUSED by run_py.sh: the first argument must be a script file ending in .py; nothing was run" >&2; exit 2 ;;
esac
[ -f "$1" ] || { echo "REFUSED by run_py.sh: no such script file; nothing was run" >&2; exit 2; }
export PYTHONDONTWRITEBYTECODE=1 PYTHONUTF8=1 PYTHONIOENCODING=utf-8
exec python -X utf8 -B "$@"

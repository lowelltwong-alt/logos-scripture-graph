"""Arms the M8 scratch-write guard in a child Python process, and only when the guard's environment says so.
This directory is put on PYTHONPATH by ../_scratch_write_guard.py; nothing else should ever add it."""
import os as _os

if _os.environ.get("M8_SCRATCH_GUARD_ROOTS"):
    import importlib.util as _ilu
    _p = _os.path.join(_os.path.dirname(_os.path.dirname(_os.path.realpath(__file__))), "_scratch_write_guard.py")
    _spec = _ilu.spec_from_file_location("_m8_scratch_write_guard", _p)
    _m = _ilu.module_from_spec(_spec)
    _spec.loader.exec_module(_m)
    _m.install(_os.environ["M8_SCRATCH_GUARD_ROOTS"].split(_os.pathsep))

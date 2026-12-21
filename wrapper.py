import runpy
import sys
from importlib.util import find_spec


def tvb():
    app_spec = find_spec("tvb_bin.tvb_bin.app")

    sys.argv = [app_spec.origin, *sys.argv[1:]]

    runpy.run_path(app_spec.origin, run_name="__main__")

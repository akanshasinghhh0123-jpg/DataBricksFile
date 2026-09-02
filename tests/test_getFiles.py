import tempfile
import unittest
from pathlib import Path

import importlib.util


ROOT = Path(__file__).resolve().parents[1]
MODULE_PATH = ROOT / "PysparkWithDatabricks" / "getFiles.py"


def load_module():
    spec = importlib.util.spec_from_file_location("getFiles", MODULE_PATH)
    module = importlib.util.module_from_spec(spec)
    assert spec.loader is not None
    spec.loader.exec_module(module)
    return module


class ResolveJavaHomeTests(unittest.TestCase):
    def test_prefers_java21_when_available(self):
        module = load_module()

        with tempfile.TemporaryDirectory() as tmpdir:
            tmp = Path(tmpdir)
            java21 = tmp / "java21"
            java25 = tmp / "java25"
            (java21 / "bin").mkdir(parents=True)
            (java25 / "bin").mkdir(parents=True)
            (java21 / "bin" / "java").touch()
            (java25 / "bin" / "java").touch()

            resolved = module.resolve_java_home([java21, java25])

            self.assertEqual(resolved, java21)


if __name__ == "__main__":
    unittest.main()

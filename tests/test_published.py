import json
import os
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from scripts import published


def release(tag, draft=False, prerelease=False):
    return {"draft": draft, "prerelease": prerelease, "tag_name": tag}


class PublicationTests(unittest.TestCase):
    def test_numeric_order_and_unstable_releases(self):
        current = {"rust": "0.9.0", "python": "0.2.0"}
        tags = [release("rust/v0.10.0"), release("rust/v0.1.0"),
                release("rust/v1.0.0", draft=True), release("python/v1.0.0", prerelease=True),
                release("rust/v2.0.0-beta.1"), release("unknown/v1.0.0")]
        self.assertEqual(published.candidates(current, tags), {"rust": "0.10.0", "python": "0.2.0"})

    def test_update_only_available_package_and_repeat(self):
        previous = Path.cwd()
        with tempfile.TemporaryDirectory() as tmp:
            os.chdir(tmp)
            try:
                for sdk in ("rust", "java"):
                    Path(sdk).mkdir()
                    Path(sdk, "README.md").write_text("0.2.0")
                Path("README.md").write_text("| [Java](jar) | 0.2.0 |\n| [Rust](crate) | 0.2.0 |\n")
                published.MANIFEST.write_text('{"java":"0.2.0","rust":"0.2.0"}')
                tags = [[release("java/v0.3.0"), release("rust/v0.4.0")]]
                with patch("subprocess.check_output", return_value=json.dumps(tags)), patch.object(
                    published, "available", side_effect=lambda sdk, v: sdk == "rust"
                ):
                    published.sync()
                    published.sync()
                self.assertEqual(json.loads(published.MANIFEST.read_text()), {"java": "0.2.0", "rust": "0.4.0"})
                self.assertEqual(Path("rust/README.md").read_text(), "0.4.0")
                self.assertEqual(Path("java/README.md").read_text(), "0.2.0")
            finally:
                os.chdir(previous)

from pathlib import Path
import unittest
from zipfile import ZipFile


class Release(unittest.TestCase):
    def test_release(self):
        root = Path(__file__).resolve().parents[1]
        public = root / 'docs'
        self.assertEqual({p.name for p in public.iterdir()}, {'index.html', 'kiss-for-ai.zip'})
        with ZipFile(public / 'kiss-for-ai.zip') as archive:
            files = {'kiss-for-ai/SKILL.md': 'skills/kiss-for-ai/SKILL.md',
                     'kiss-for-ai/LICENSE': 'LICENSE'}
            self.assertCountEqual(archive.namelist(), files)
            for name, source in files.items():
                self.assertEqual(archive.read(name), (root / source).read_bytes())

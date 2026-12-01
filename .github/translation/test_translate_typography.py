import contextlib
import io
import json
import os
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

import translate


class TranslationTypographyTests(unittest.TestCase):
    def test_french_cached_translation_preserves_protected_text(self):
        source = "Hello `x = 'hello'`!"
        glossary = translate.Glossary([], "fr")
        translator = translate.Translator("en", "fr", glossary, {}, "unused")
        self.assertEqual(translator(source), source)
        key, masked = next(iter(translator.missing.items()))
        self.assertEqual(masked, "Hello X0!")
        translator.cache[key] = "L'ami X0 : 50% !"

        self.assertEqual(
            translator(source),
            "L’ami `x = 'hello'`\u00a0: 50\u00a0%\u202f!",
        )
        self.assertEqual(translator.cache[key], "L'ami X0 : 50% !")

        spanish = translate.Translator("en", "es", glossary, translator.cache, "unused")
        self.assertEqual(spanish(source), "L'ami `x = 'hello'` : 50% !")

    def test_rendered_files_use_french_typography_without_touching_cache(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            source_dir = root / "pipelines"
            source_dir.mkdir()
            (source_dir / "pipeline.json").write_text(
                json.dumps({"metadata": {"name": "Hello!", "description": "Say hello!"}}),
                encoding="utf-8",
            )
            (source_dir / "guide.md").write_text(
                "# Hello!\n\n`x = 'hello'`\n\n## References\nSmith's work.\n",
                encoding="utf-8",
            )
            config = root / "translation.config.yml"
            config.write_text(
                "source_dir: pipelines\nsource: en\nlanguages: [fr, es]\ninclude: ['*.json', '*.md']\n",
                encoding="utf-8",
            )
            translations = {
                "fr": {"Hello!": "L'ami !", "Say hello!": "50% : « bonjour » !",
                       "References": "Références"},
                "es": {"Hello!": "Hola !", "Say hello!": "50% : hola !",
                       "References": "Referencias"},
            }

            def fetch(translator):
                for key, text in translator.missing.items():
                    translator.cache[key] = translations[translator.lang][text]
                translator.missing.clear()

            with patch.object(translate, "ROOT", root), patch.object(translate, "CONFIG", config), \
                    patch.object(translate.Translator, "fetch", fetch), \
                    patch.dict(os.environ, {"LIBRETRANSLATE_API_KEY": "unused"}), \
                    patch.object(sys, "argv", ["translate.py"]), \
                    contextlib.redirect_stdout(io.StringIO()):
                translate.main()
                french_json = json.loads((source_dir / ".fr/pipeline.json").read_text(encoding="utf-8"))
                self.assertEqual(french_json["metadata"]["name"], "L’ami\u202f!")
                self.assertEqual(
                    french_json["metadata"]["description"],
                    "50\u00a0%\u00a0: «\u00a0bonjour\u00a0»\u202f!",
                )
                self.assertEqual(
                    (source_dir / ".fr/guide.md").read_text(encoding="utf-8"),
                    "# L’ami\u202f!\n\n`x = 'hello'`\n\n## Références\nSmith's work.\n",
                )
                spanish_json = json.loads((source_dir / ".es/pipeline.json").read_text(encoding="utf-8"))
                self.assertEqual(spanish_json["metadata"]["name"], "Hola !")
                cache_path = source_dir / ".fr/cache.json"
                cache = json.loads(cache_path.read_text(encoding="utf-8"))
                self.assertIn("L'ami !", cache.values())
                original_output = (source_dir / ".fr/pipeline.json").read_bytes()
                translate.main()
                self.assertEqual((source_dir / ".fr/pipeline.json").read_bytes(), original_output)
                self.assertEqual(json.loads(cache_path.read_text(encoding="utf-8")), cache)

    def test_dry_run_writes_nothing(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / "pipelines").mkdir()
            (root / "pipelines/source.md").write_text("Hello!\n", encoding="utf-8")
            config = root / "translation.config.yml"
            config.write_text("languages: [fr]\ninclude: ['*.md']\n", encoding="utf-8")
            with patch.object(translate, "ROOT", root), patch.object(translate, "CONFIG", config), \
                    patch.object(sys, "argv", ["translate.py", "--dry-run"]), \
                    contextlib.redirect_stdout(io.StringIO()):
                translate.main()
            self.assertFalse((root / "pipelines/.fr").exists())


if __name__ == "__main__":
    unittest.main()

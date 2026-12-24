"""Checks that the documentation matches the code."""
import contextlib
import inspect
import io
import pathlib
import re
import unittest

from notifications import channel, dispatcher, notification, registry
from notifications.channels import email_channel, push_channel, sms_channel, whatsapp_channel

ROOT = pathlib.Path(__file__).resolve().parent.parent
MODULES = [notification, channel, dispatcher, registry,
           email_channel, push_channel, sms_channel, whatsapp_channel]


def public_callables():
    """Yield (name, object) for each public class, method and function."""
    for module in MODULES:
        for name, obj in vars(module).items():
            if name.startswith("_") or getattr(obj, "__module__", None) != module.__name__:
                continue
            yield name, obj
            if inspect.isclass(obj):
                for method, func in vars(obj).items():
                    if inspect.isfunction(func) and not method.startswith("_"):
                        yield f"{name}.{method}", func


def type_name(annotation):
    return re.sub(r"\b(?:typing|notifications(?:\.\w+)*)\.", "", inspect.formatannotation(annotation))


class DocumentationTests(unittest.TestCase):
    def test_every_public_item_has_its_own_docstring(self):
        missing = [name for name, obj in public_callables() if not obj.__dict__.get("__doc__", obj.__doc__)]
        self.assertEqual(missing, [])

    def test_api_table_matches_the_type_hints(self):
        api = (ROOT / "API.md").read_text(encoding="utf-8")
        functions = [(name, obj) for name, obj in public_callables() if inspect.isfunction(obj)]
        self.assertEqual(len(functions), 7)
        for name, func in functions:
            signature = inspect.signature(func)
            params = ", ".join(f"{p.name}: {type_name(p.annotation)}"
                               for p in signature.parameters.values() if p.name != "self")
            params = f"`{params}`" if params else "none"
            row = f"| `{name}` | {params} | `{type_name(signature.return_annotation)}` |"
            with self.subTest(name):
                self.assertIn(row, api)

    def test_readme_examples_print_what_the_readme_says(self):
        readme = (ROOT / "README.md").read_text(encoding="utf-8")
        examples = re.findall(r"```python\n(.*?)```\n\n```\n(.*?)```", readme, re.S)
        self.assertEqual(len(examples), 2)
        for code, expected in examples:
            output = io.StringIO()
            with contextlib.redirect_stdout(output):
                exec(code, {"__name__": "example"})
            self.assertEqual(output.getvalue(), expected)


if __name__ == "__main__":
    unittest.main()

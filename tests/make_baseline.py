"""Records a SHA-256 hash of every existing source file into baseline.json.
Run once, BEFORE adding a new channel, then commit baseline.json."""
import hashlib
import json
import pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent


def source_files():
    for path in sorted(ROOT.rglob("*.py")):
        rel = path.relative_to(ROOT).as_posix()
        if rel.startswith("tests/"):
            continue
        yield rel, hashlib.sha256(path.read_bytes()).hexdigest()


if __name__ == "__main__":
    data = dict(source_files())
    (ROOT / "tests" / "baseline.json").write_text(json.dumps(data, indent=2))
    print(f"Baseline written for {len(data)} files")

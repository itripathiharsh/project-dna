"""Analyzing the same code again must give the same result as the first time."""
import subprocess

from dna.api.analysis import run_full_analysis
from dna.storage.store import SCStore

SOURCE = """import os


class Greeter:
    def hello(self, name):
        if name:
            return name
        return os.getcwd()
"""


def _git(repo, *args):
    subprocess.run(
        ["git", "-c", "user.name=test", "-c", "user.email=test@example.com", *args],
        cwd=repo, check=True, capture_output=True,
    )


def _entities(path):
    with SCStore(str(path)) as store:
        return {e.uid for e in store.load_entity_graph().entities}


def test_repeat_and_second_branch_keep_all_entities(tmp_path, monkeypatch):
    repo = tmp_path / "repo"
    repo.mkdir()
    (repo / "greeter.py").write_text(SOURCE)
    (repo / "extra.py").write_text("def extra():\n    return 1\n")
    _git(repo, "init", "-q", "-b", "main")
    _git(repo, "add", ".")
    _git(repo, "commit", "-qm", "first")

    out = tmp_path / "out"
    out.mkdir()
    monkeypatch.chdir(out)
    # Under pytest the config points at a database that is wiped before every run,
    # which would hide the bug. Use the real file layout instead.
    monkeypatch.delenv("PYTEST_CURRENT_TEST", raising=False)

    run_full_analysis(str(repo), "main")
    first = _entities(out / "sc_store_main.db")
    assert any("Greeter" in uid for uid in first)

    run_full_analysis(str(repo), "main")
    assert _entities(out / "sc_store_main.db") == first

    run_full_analysis(str(repo), "dev")
    assert _entities(out / "sc_store_dev.db") == first

    # A deleted file must not linger from the earlier run.
    (repo / "extra.py").unlink()
    run_full_analysis(str(repo), "main")
    assert not any("extra" in uid for uid in _entities(out / "sc_store_main.db"))

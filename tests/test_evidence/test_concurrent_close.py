"""The analysis engines open, write and close one evidence database in parallel."""
from concurrent.futures import ThreadPoolExecutor

from dna.evidence.store import EvidenceStore


def test_parallel_open_and_close(tmp_path):
    path = str(tmp_path / "ev_store.db")
    with EvidenceStore(path):
        pass

    def write(n):
        with EvidenceStore(path) as store:
            with store.transaction():
                store.add_evidence("metric", {"n": n}, source="test")

    with ThreadPoolExecutor(max_workers=4) as pool:
        list(pool.map(write, range(200)))  # raises if any open or close failed

    with EvidenceStore(path) as store:
        assert store.count() == 200

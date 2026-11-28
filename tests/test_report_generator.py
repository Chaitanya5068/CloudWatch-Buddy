import csv
from src.utils import report_generator

def test_report(tmp_path, monkeypatch):
    monkeypatch.setattr(report_generator, "REPORT_DIR", tmp_path)
    path = report_generator.generate_report([{"name": "=1+1", "health": "HEALTHY"}])
    with path.open(newline="", encoding="utf-8") as stream:
        rows = list(csv.DictReader(stream))
    assert rows[0]["name"] == "'=1+1"
    assert rows[0]["health"] == "HEALTHY"

def test_empty_report(tmp_path, monkeypatch):
    monkeypatch.setattr(report_generator, "REPORT_DIR", tmp_path)
    path = report_generator.generate_report([])
    assert len(path.read_text().splitlines()) == 1

import csv
import io

from data_csv_normaliser import normalise_csv_text, normalise_file
from data_csv_normaliser.cli import main


def test_semicolon_and_ragged():
    text = "a;b;c\n1;2\n3;4;5;6\n"
    out, stats = normalise_csv_text(text)
    rows = list(csv.reader(io.StringIO(out)))
    assert stats["delimiter"] == ";"
    assert stats["padded"] == 1 and stats["truncated"] == 1
    assert rows == [["a", "b", "c"], ["1", "2", ""], ["3", "4", "5"]]
    assert "\r\n" in out


def test_bom_and_latin1(tmp_path):
    target = tmp_path / "messy.csv"
    target.write_bytes(b"\xef\xbb\xbf" + b"name,city\r\ncafe,Oslo\r\n")
    out, stats = normalise_file(target)
    assert "BOM" in stats["encoding"]
    latin = tmp_path / "latin.csv"
    latin.write_bytes("name\ncafé\n".encode("latin-1"))
    out2, stats2 = normalise_file(latin)
    assert "latin-1" in stats2["encoding"]
    assert "café" in out2


def test_cli(tmp_path, capsys):
    target = tmp_path / "in.csv"
    target.write_text("a;b\n1;2\n")
    assert main([str(target)]) == 0
    assert "a,b" in capsys.readouterr().out

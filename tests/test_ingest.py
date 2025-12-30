import pytest
import tempfile
import os
from src.ingest import read_csv


def test_read_csv_valid():
    csv_content = "id,name,age\n1,Alice,30\n2,Bob,25"

    with tempfile.NamedTemporaryFile(mode="w+", suffix=".csv", delete=False) as tmp:
        tmp.write(csv_content)
        tmp_path = tmp.name

    try:
        result = read_csv(tmp_path)

        assert len(result) == 2
        assert result[0] == {"id": "1", "name": "Alice", "age": "30"}
        assert "id" in result[1]
        assert "name" in result[1]
        assert "age" in result[1]
    finally:
        os.remove(tmp_path)


def test_read_csv_missing_file():
    with pytest.raises(FileNotFoundError):
        read_csv("does_not_exist.csv")

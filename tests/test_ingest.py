import pytest
import tempfile
import os
from src.ingest import read_csv

def test_read_csv_valid():
    """Test 1: Verify read_csv correctly parses a valid CSV file."""
    # 1. Create a temp CSV file with sample data
    csv_content = "id,name,age\n1,Alice,30\n2,Bob,25"
    
    # Use NamedTemporaryFile so it has a path on disk
    with tempfile.NamedTemporaryFile(mode='w+', suffix='.csv', delete=False) as tmp:
        tmp.write(csv_content)
        tmp_path = tmp.name
    
    try:
        # 2. Call the function
        result = read_csv(tmp_path)
        
        # 3. Assertions
        assert len(result) == 2  # Length is correct
        assert result[0] == {"id": "1", "name": "Alice", "age": "30"} # Keys exist and match
        assert "id" in result[1]
        assert "name" in result[1]
        assert "age" in result[1]
        
    finally:
        # Cleanup: remove the temp file
        if os.path.exists(tmp_path):
            os.remove(tmp_path)

def test_read_csv_missing_file():
    """Test 2: Verify read_csv raises FileNotFoundError for non-existent files."""
    with pytest.raises(FileNotFoundError):
        read_csv("does_not_exist.csv")

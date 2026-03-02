import pytest
from app.service import load_data

def test_load_data():
    with pytest.raises(FileNotFoundError):
        load_data()
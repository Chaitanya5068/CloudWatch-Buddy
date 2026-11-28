import pytest
from src.config import validate_settings

@pytest.mark.parametrize("threshold,period,project", [(0,300,"x"),(101,300,"x"),(80,0,"x"),(80,61,"x"),(80,300," ")])
def test_invalid_settings(threshold, period, project):
    with pytest.raises(ValueError):
        validate_settings(threshold, period, project)

def test_valid_settings():
    validate_settings(80, 300, "CloudWatch-Buddy")

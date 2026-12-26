import pytest
from datetime import datetime
from src.models.telemetry import TelemetryRecord
from pydantic import ValidationError

@pytest.mark.parametrize("speed", [-1,401])
def test_speed_outside_range_rejected(speed):
    
    data = {
        "timestamp": datetime.now(),
        "speed": speed,
        "driver_number":10
    }

    with pytest.raises(ValidationError) as error:
        TelemetryRecord(**data)

    assert any(item['loc'] == ('speed',) for item in error.value.errors())

@pytest.mark.parametrize("speed", [0, 400])
def test_speed_inside_range_accepted(speed):
    data = {
        "timestamp": datetime.now(),
        "speed": speed,
        "driver_number":10
    }

    record = TelemetryRecord(**data)
    assert record.speed == speed


@pytest.mark.parametrize("source", ["", "   "])
def test_source_empty_rejected(source):
    data = {
        "timestamp": datetime.now(),
        "speed": 100,
        "driver_number":10,
        "source": source
    }

    with pytest.raises(ValidationError) as error:
        TelemetryRecord(**data)

    assert any(item["loc"] == ("source",) for item in error.value.errors())

@pytest.mark.parametrize("source", ["valid_source"])
def test_source_non_empty_accepted(source):
    data = {
        "timestamp": datetime.now(),
        "speed": 100,
        "driver_number":10,
        "source": source
    }

    record = TelemetryRecord(**data)
    assert record.source == source

@pytest.mark.parametrize("drs", [-1, 15])
def test_drs_outside_range_rejected(drs):
    data = {
        "timestamp": datetime.now(),
        "speed": 100,
        "driver_number":10,
        "drs": drs
    }

    with pytest.raises(ValidationError) as error:
        TelemetryRecord(**data)

    assert any(item["loc"] == ("drs",) for item in error.value.errors())

@pytest.mark.parametrize("drs", [0, 1, 2, 3, 8, 10, 12, 14])
def test_drs_correct_vals_in_range_accepted(drs):
    data = {
        "timestamp": datetime.now(),
        "speed": 100,
        "driver_number":10,
        "drs": drs
    }

    record = TelemetryRecord(**data)
    assert record.drs == drs

@pytest.mark.parametrize("drs", [4, 5, 6, 7, 9, 11, 13])
def test_drs_incorrect_vals_in_range_rejected(drs):
    data = {
        "timestamp": datetime.now(),
        "speed": 100,
        "driver_number":10,
        "drs": drs
    }

    with pytest.raises(ValidationError) as error:
        TelemetryRecord(**data)

    assert any(item["loc"] == ("drs",) for item in error.value.errors())
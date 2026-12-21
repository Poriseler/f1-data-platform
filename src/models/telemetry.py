from pydantic import BaseModel, field, ValidationError, field_validator
from datetime import datetime, date

class TelemetryRecord(BaseModel):
    """
    Represents a single telemetry record containing various data points collected during a session.
    """

    timestamp: datetime = field(ge=date(year=1930))
    driver_number: int = field (ge=1, le=99)
    speed: float = field(ge=0, le=400)
    throttle: float = field(ge=0, le=100, default=0)
    brake: bool = field(default=False)
    rpm: int = field(ge=0, le=20000, default=0)
    n_gear: int = field(ge=0, default=0)
    drs: int = field(default=0, ge=0, le=14, description="Marks different modes of the DRS")
    source:str = field(default="unknown", min_len=1)

    @field_validator("timestamp")
    @classmethod
    def validate_timestamp(cls,value) -> datetime:
        if value > datetime.now():
            raise ValidationError("Timestamp cannot be in the future")
        return value

    @field_validator("source")
    @classmethod
    def validate_source(cls, value: str) -> str:
        if not value.strip():
            raise ValidationError("Source cannot be empty")
        return value

    @field_validator("drs")
    @classmethod
    def validate_drs(cls, value: int) -> int:
        if value not in [0,1,2,3,8,10,12,14]:
            raise ValidationError("Unknown DRS mode")
        return value
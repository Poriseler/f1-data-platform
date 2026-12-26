from pydantic import BaseModel, Field, field_validator
from datetime import datetime, date

class TelemetryRecord(BaseModel):
    """
    Represents a single telemetry record containing various data points collected during a session.
    """

    timestamp: datetime = Field(ge=date(year=1930, month=1, day=1))
    driver_number: int = Field (ge=1, le=99)
    speed: float = Field(ge=0, le=400)
    throttle: float = Field(ge=0, le=100, default=0)
    brake: bool = Field(default=False)
    rpm: int = Field(ge=0, le=20000, default=0)
    n_gear: int = Field(ge=0, default=0)
    drs: int = Field(default=0, ge=0, le=14, description="Marks different modes of the DRS")
    source:str = Field(default="unknown", min_len=1)

    @field_validator("timestamp")
    @classmethod
    def validate_timestamp(cls,value) -> datetime:
        if value > datetime.now():
            raise ValueError("Timestamp cannot be in the future")
        return value

    @field_validator("source")
    @classmethod
    def validate_source(cls, value: str) -> str:
        if not value.strip():
            raise ValueError("Source cannot be empty")
        return value

    @field_validator("drs")
    @classmethod
    def validate_drs(cls, value: int) -> int:
        if value not in [0,1,2,3,8,10,12,14]:
            raise ValueError("Unknown DRS mode")
        return value
from pydantic import BaseModel, Field

class Detection(BaseModel):
    class_id: int
    label: str
    confidence: float = Field(ge=0, le=1)
    box: list[float] = Field(min_length=4, max_length=4)

class PredictionResponse(BaseModel):
    filename: str
    width: int
    height: int
    detections: list[Detection]
    counts: dict[str, int]
    has_smoke: bool
    has_fire: bool
    model: str
    inference_ms: float
    disclaimer: str

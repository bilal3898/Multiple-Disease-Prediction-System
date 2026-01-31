"""
Database Models for Predictions
"""

import uuid
from sqlalchemy import Column, String, Float, DateTime, ForeignKey
from sqlalchemy.dialects.postgresql import UUID, JSONB
from sqlalchemy.sql import func

from src.config.database import Base


class PredictionRequest(Base):
    __tablename__ = "prediction_requests"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    disease_type = Column(String(50), nullable=False)
    input_data = Column(JSONB, nullable=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now())


class PredictionResult(Base):
    __tablename__ = "prediction_results"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    request_id = Column(UUID(as_uuid=True), ForeignKey("prediction_requests.id"))
    prediction = Column(String(20), nullable=False)
    probability = Column(Float, nullable=False)
    risk_level = Column(String(20), nullable=False)
    model_version = Column(String(20))
    created_at = Column(DateTime(timezone=True), server_default=func.now())

"""Project 4: Time Series Forecasting - Config & Database & Service"""
import os; from dataclasses import dataclass, field
from datetime import datetime
from enum import Enum
from sqlalchemy import create_engine, Column, Integer, String, Float, DateTime, Boolean, ForeignKey, Text, Enum as SQLEnum
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker, relationship
from pathlib import Path; import logging

@dataclass
class AppConfig:
    flask_port: int = int(os.getenv('FLASK_PORT', 5004))
    database_url: str = os.getenv('DATABASE_URL', 'sqlite:///forecasting.db')
    model_type: str = os.getenv('MODEL_TYPE', 'lstm')
    forecast_horizon: int = int(os.getenv('FORECAST_HORIZON', 30))
    debug: bool = os.getenv('FLASK_DEBUG', 'True').lower() == 'true'

Base = declarative_base()

class TimeSeries(Base):
    __tablename__ = 'timeseries'
    id = Column(Integer, primary_key=True)
    series_id = Column(String(100), unique=True)
    timestamp = Column(DateTime, default=datetime.utcnow)
    value = Column(Float)
    category = Column(String(100))

class Forecast(Base):
    __tablename__ = 'forecasts'
    id = Column(Integer, primary_key=True)
    series_id = Column(String(100), ForeignKey('timeseries.id'))
    forecast_value = Column(Float)
    confidence_lower = Column(Float)
    confidence_upper = Column(Float)
    timestamp = Column(DateTime, default=datetime.utcnow)

class TrainedModel(Base):
    __tablename__ = 'trained_models'
    id = Column(Integer, primary_key=True)
    model_name = Column(String(255))
    series_id = Column(String(100))
    model_type = Column(String(50))
    rmse = Column(Float)
    mae = Column(Float)
    created_at = Column(DateTime, default=datetime.utcnow)

class Metric(Base):
    __tablename__ = 'metrics'
    id = Column(Integer, primary_key=True)
    metric_date = Column(DateTime, default=datetime.utcnow)
    series_count = Column(Integer)
    forecast_count = Column(Integer)
    avg_rmse = Column(Float)

def init_db(database_url):
    engine = create_engine(database_url)
    Base.metadata.create_all(engine)
    SessionLocal = sessionmaker(bind=engine)
    return engine, SessionLocal

class ForecastService:
    def __init__(self, session): self.session = session
    def get_forecast_summary(self):
        from sqlalchemy import func
        series_count = self.session.query(func.count(TimeSeries.id)).scalar() or 0
        forecast_count = self.session.query(func.count(Forecast.id)).scalar() or 0
        avg_rmse = self.session.query(func.avg(TrainedModel.rmse)).scalar() or 0.0
        return {'series_count': series_count, 'forecast_count': forecast_count, 'avg_rmse': float(avg_rmse)}
    def get_recent_forecasts(self, limit=20):
        from sqlalchemy import func
        forecasts = self.session.query(Forecast).order_by(Forecast.timestamp.desc()).limit(limit).all()
        return [{'series_id': f.series_id, 'forecast': f.forecast_value, 'confidence': (f.confidence_lower, f.confidence_upper)} for f in forecasts]
    def get_model_performance(self):
        from sqlalchemy import func
        models = self.session.query(func.distinct(TrainedModel.model_type), func.avg(TrainedModel.rmse), func.avg(TrainedModel.mae)).group_by(TrainedModel.model_type).all()
        return [{'model_type': m[0], 'avg_rmse': float(m[1] or 0), 'avg_mae': float(m[2] or 0)} for m in models]

config = AppConfig()

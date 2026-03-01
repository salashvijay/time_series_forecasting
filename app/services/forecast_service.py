"""Time Series Forecasting Service"""
from datetime import datetime, timedelta
from sqlalchemy import func, desc

class ForecastServiceImpl:
    def __init__(self, session): self.session = session
    def get_forecast_summary(self):
        from app.config.settings import TimeSeries, Forecast, TrainedModel
        total_series = self.session.query(func.count(TimeSeries.id)).scalar() or 0
        total_forecasts = self.session.query(func.count(Forecast.id)).scalar() or 0
        models = self.session.query(func.count(TrainedModel.id)).scalar() or 0
        return {'total_series': total_series, 'total_forecasts': total_forecasts, 'trained_models': models}
    def get_recent_forecasts(self, limit=20):
        from app.config.settings import Forecast
        recent = self.session.query(Forecast).order_by(desc(Forecast.forecast_date)).limit(limit).all()
        return [{'id': f.id, 'forecast_value': float(f.predicted_value), 'confidence': f.confidence} for f in recent]
    def get_model_performance(self):
        from app.config.settings import TrainedModel
        latest = self.session.query(TrainedModel).order_by(desc(TrainedModel.training_date)).first()
        if latest: return {'mae': float(latest.mae), 'rmse': float(latest.rmse), 'accuracy': float(latest.accuracy)}
        return {'mae': 0, 'rmse': 0, 'accuracy': 0}
    def get_time_series_list(self, limit=10):
        from app.config.settings import TimeSeries
        series = self.session.query(TimeSeries).limit(limit).all()
        return [{'id': s.id, 'name': s.name, 'data_points': s.data_points} for s in series]
    def get_forecast_trend(self, days=30):
        from app.config.settings import Forecast
        start = datetime.utcnow() - timedelta(days=days)
        trend = self.session.query(func.date(Forecast.forecast_date), func.avg(Forecast.predicted_value)).filter(Forecast.forecast_date >= start).group_by(func.date(Forecast.forecast_date)).all()
        return [{'date': str(d[0]), 'avg_value': float(d[1])} for d in trend]
    def get_confidence_distribution(self):
        from app.config.settings import Forecast
        confs = self.session.query(Forecast.confidence, func.count(Forecast.id)).group_by(Forecast.confidence).all()
        return [{'confidence': c[0], 'count': c[1]} for c in confs]
    def get_anomalies_in_forecast(self, threshold=2.0):
        from app.config.settings import Forecast
        anomalies = self.session.query(Forecast).filter(Forecast.std_deviation > threshold).all()
        return [{'id': a.id, 'std_dev': float(a.std_deviation)} for a in anomalies]
    def get_accuracy_trend(self, limit=20):
        from app.config.settings import TrainedModel
        models = self.session.query(TrainedModel).order_by(desc(TrainedModel.training_date)).limit(limit).all()
        return [{'date': m.training_date.isoformat(), 'accuracy': float(m.accuracy), 'rmse': float(m.rmse)} for m in models]

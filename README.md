# Time Series Forecasting System

**ML Portfolio Project**: LSTM-based time series prediction with confidence intervals.

## Features
- ✅ LSTM neural network for sequence prediction
- ✅ Multi-step ahead forecasting
- ✅ Confidence interval estimation
- ✅ Anomaly detection in predictions
- ✅ Model performance tracking
- ✅ Accuracy metrics (MAE, RMSE, MAPE)
- ✅ REST API (10+ endpoints)

## Quick Start
```bash
bash setup.sh
python run.py
```

## API Endpoints
- `GET /api/health` - Health check
- `GET /api/summary` - Forecast summary
- `GET /api/forecasts` - Recent predictions
- `GET /api/performance` - Model metrics
- `GET /api/series` - Time series list
- `GET /api/trend` - Historic trend
- `GET /api/confidence-dist` - Confidence distribution
- `GET /api/anomalies` - Anomalies detected
- `GET /api/accuracy-trend` - Model improvement
- `POST /api/forecast` - Generate new forecast

## Docker Deployment
```bash
docker build -t time-series-forecasting .
docker run -p 5004:5004 time-series-forecasting
```

## Training
- Forecast horizon: 30 days (configurable)
- Model: LSTM with look-back window
- Retrain interval: Weekly
- Metrics: MAE, RMSE, MAPE

## Database Models
- TimeSeries: raw input data
- Forecast: predictions with confidence
- TrainedModel: model metadata & performance

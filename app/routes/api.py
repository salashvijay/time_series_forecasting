"""Time Series Forecasting API"""
from flask import Blueprint, jsonify, request
from app.services.forecast_service import ForecastServiceImpl

api_bp = Blueprint('api', __name__, url_prefix='/api')

@api_bp.route('/health', methods=['GET'])
def health(): return jsonify({'status': 'healthy'}), 200

@api_bp.route('/summary', methods=['GET'])
def summary():
    from app import db
    return jsonify(ForecastServiceImpl(db.session).get_forecast_summary()), 200

@api_bp.route('/forecasts', methods=['GET'])
def forecasts():
    from app import db
    limit = request.args.get('limit', 20, type=int)
    return jsonify(ForecastServiceImpl(db.session).get_recent_forecasts(limit)), 200

@api_bp.route('/performance', methods=['GET'])
def performance():
    from app import db
    return jsonify(ForecastServiceImpl(db.session).get_model_performance()), 200

@api_bp.route('/series', methods=['GET'])
def series():
    from app import db
    limit = request.args.get('limit', 10, type=int)
    return jsonify(ForecastServiceImpl(db.session).get_time_series_list(limit)), 200

@api_bp.route('/trend', methods=['GET'])
def trend():
    from app import db
    days = request.args.get('days', 30, type=int)
    return jsonify(ForecastServiceImpl(db.session).get_forecast_trend(days)), 200

@api_bp.route('/confidence-dist', methods=['GET'])
def confidence():
    from app import db
    return jsonify(ForecastServiceImpl(db.session).get_confidence_distribution()), 200

@api_bp.route('/anomalies', methods=['GET'])
def anomalies():
    from app import db
    threshold = request.args.get('threshold', 2.0, type=float)
    return jsonify(ForecastServiceImpl(db.session).get_anomalies_in_forecast(threshold)), 200

@api_bp.route('/accuracy-trend', methods=['GET'])
def accuracy_trend():
    from app import db
    return jsonify(ForecastServiceImpl(db.session).get_accuracy_trend()), 200

@api_bp.route('/forecast', methods=['POST'])
def create_forecast():
    from app import db
    from app.config.settings import Forecast
    data = request.get_json()
    forecast = Forecast(predicted_value=data.get('value'), confidence=data.get('confidence', 0.95))
    db.session.add(forecast)
    db.session.commit()
    return jsonify({'message': 'Forecast created', 'id': forecast.id}), 201

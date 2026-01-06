# monitoring/metrics_exporter.py
from prometheus_client import Counter, Gauge, Histogram, start_http_server
import time

class MetricsExporter:
    def __init__(self):
        # Counters
        self.weighing_total = Counter(
            'weighing_transactions_total',
            'Total number of weighing transactions',
            ['type']  # first_weighing, second_weighing
        )
        
        self.errors_total = Counter(
            'system_errors_total',
            'Total number of system errors',
            ['component']
        )
        
        # Gauges
        self.current_weight = Gauge(
            'current_weight_kg',
            'Current weight reading in kilograms'
        )
        
        self.active_sessions = Gauge(
            'active_weighing_sessions',
            'Number of active weighing sessions'
        )
        
        self.sync_queue_size = Gauge(
            'sync_queue_size',
            'Number of records waiting to sync'
        )
        
        # Histograms
        self.weighing_duration = Histogram(
            'weighing_duration_seconds',
            'Time taken for complete weighing process'
        )
        
        self.ocr_duration = Histogram(
            'ocr_processing_seconds',
            'Time taken for license plate recognition'
        )
    
    def start_metrics_server(self, port=9090):
        """Start Prometheus metrics HTTP server"""
        start_http_server(port)
    
    def record_weighing(self, weighing_type: str, duration: float):
        """Record weighing transaction metrics"""
        self.weighing_total.labels(type=weighing_type).inc()
        self.weighing_duration.observe(duration)
    
    def record_error(self, component: str):
        """Record error occurrence"""
        self.errors_total.labels(component=component).inc()
    
    def update_weight(self, weight: float):
        """Update current weight gauge"""
        self.current_weight.set(weight)
    
    def update_sync_queue(self, size: int):
        """Update sync queue size"""
        self.sync_queue_size.set(size)
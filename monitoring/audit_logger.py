# monitoring/audit_logger.py
import logging
from logging.handlers import RotatingFileHandler, TimedRotatingFileHandler
import json
from datetime import datetime

class AuditLogger:
    def __init__(self, log_dir='logs'):
        self.log_dir = log_dir
        # Create log directory if it doesn't exist
        from pathlib import Path
        Path(log_dir).mkdir(parents=True, exist_ok=True)
        self.setup_loggers()
    
    def setup_loggers(self):
        """Setup multiple logging handlers for different purposes"""
        
        # Application log - rotates daily
        app_handler = TimedRotatingFileHandler(
            f'{self.log_dir}/application.log',
            when='midnight',
            interval=1,
            backupCount=30
        )
        app_handler.setFormatter(logging.Formatter(
            '%(asctime)s - %(name)s - %(levelname)s - %(message)s'
        ))
        
        # Transaction log - all weighing transactions
        transaction_handler = TimedRotatingFileHandler(
            f'{self.log_dir}/transactions.log',
            when='midnight',
            interval=1,
            backupCount=365  # Keep for 1 year
        )
        transaction_handler.setFormatter(logging.Formatter(
            '%(asctime)s - %(message)s'
        ))
        
        # Error log - only errors and critical issues
        error_handler = RotatingFileHandler(
            f'{self.log_dir}/errors.log',
            maxBytes=10*1024*1024,  # 10MB
            backupCount=10
        )
        error_handler.setLevel(logging.ERROR)
        error_handler.setFormatter(logging.Formatter(
            '%(asctime)s - %(name)s - %(levelname)s - %(message)s\n%(exc_info)s'
        ))
        
        # Setup root logger
        root_logger = logging.getLogger()
        root_logger.setLevel(logging.INFO)
        root_logger.addHandler(app_handler)
        root_logger.addHandler(error_handler)
        
        # Setup transaction logger
        self.transaction_logger = logging.getLogger('transactions')
        self.transaction_logger.addHandler(transaction_handler)
    
    def log_weighing_transaction(self, transaction_data: dict):
        """Log complete weighing transaction with all details"""
        log_entry = {
            'timestamp': datetime.now().isoformat(),
            'type': 'weighing_transaction',
            'data': transaction_data
        }
        self.transaction_logger.info(json.dumps(log_entry, ensure_ascii=False))
    
    def log_user_action(self, user_id: str, action: str, details: dict):
        """Log user actions for audit trail"""
        log_entry = {
            'timestamp': datetime.now().isoformat(),
            'type': 'user_action',
            'user_id': user_id,
            'action': action,
            'details': details
        }
        logging.info(json.dumps(log_entry, ensure_ascii=False))
    
    def log_system_event(self, event_type: str, details: dict):
        """Log system events like startup, shutdown, errors"""
        log_entry = {
            'timestamp': datetime.now().isoformat(),
            'type': 'system_event',
            'event_type': event_type,
            'details': details
        }
        logging.info(json.dumps(log_entry, ensure_ascii=False))
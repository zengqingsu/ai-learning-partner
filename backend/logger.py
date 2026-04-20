"""
日志记录模块 - 统一日志管理
"""

import logging
import os
from datetime import datetime

# 日志目录
LOG_DIR = "logs"
if not os.path.exists(LOG_DIR):
    os.makedirs(LOG_DIR)

# 配置日志格式
LOG_FORMAT = '%(asctime)s - %(name)s - %(levelname)s - %(message)s'
DATE_FORMAT = '%Y-%m-%d %H:%M:%S'

# 文件日志处理器
def setup_logger(name: str, log_file: str = None, level=logging.INFO):
    """设置日志器"""
    logger = logging.getLogger(name)
    logger.setLevel(level)
    
    # 控制台处理器
    console_handler = logging.StreamHandler()
    console_handler.setFormatter(logging.Formatter(LOG_FORMAT, DATE_FORMAT))
    logger.addHandler(console_handler)
    
    # 文件处理器
    if log_file:
        file_handler = logging.FileHandler(f"{LOG_DIR}/{log_file}")
        file_handler.setFormatter(logging.Formatter(LOG_FORMAT, DATE_FORMAT))
        logger.addHandler(file_handler)
    
    return logger

# 应用日志
app_logger = setup_logger('app', 'app.log')

# API日志
api_logger = setup_logger('api', 'api.log')

# 错误日志
error_logger = setup_logger('error', 'error.log', logging.ERROR)

def log_api_request(endpoint: str, method: str, status_code: int, duration: float):
    """记录API请求"""
    api_logger.info(f"{method} {endpoint} - {status_code} - {duration:.3f}s")

def log_error(error: Exception, context: str = ""):
    """记录错误"""
    error_logger.error(f"{context}: {str(error)}")

def log_user_action(user_id: int, action: str, details: str = ""):
    """记录用户操作"""
    app_logger.info(f"User {user_id}: {action} - {details}")
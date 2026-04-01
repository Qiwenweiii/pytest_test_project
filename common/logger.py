import logging
import os
from config.base_path import BASE_DIR


class LoggerUtil:
    @staticmethod
    def create_logger():
        # 创建一个名为"test_log"的logger对象
        logger = logging.getLogger("test_log")
        # 设置logger的日志级别为INFO
        logger.setLevel(logging.INFO)

        # 如果logger已经存在handlers，直接返回，避免重复添加
        if logger.handlers:
            return logger

        # 日志格式
        formatter = logging.Formatter("%(asctime)s | %(levelname)s | %(message)s")

        # 控制台输出
        console_handler = logging.StreamHandler()
        console_handler.setFormatter(formatter)

        # 文件输出
        log_path = os.path.join(BASE_DIR, "logs")
        if not os.path.exists(log_path):
            os.mkdir(log_path)

        file_handler = logging.FileHandler(
            os.path.join(log_path, "test.log"), encoding="utf-8"
        )
        file_handler.setFormatter(formatter)

        # 添加handler
        logger.addHandler(console_handler)
        logger.addHandler(file_handler)

        return logger


# 👉 创建一个全局logger（直接用）
logger = LoggerUtil.create_logger()

import requests
from common.logger import logger
from common.config_util import ConfigUtil


class RequestUtil:
    token = None
    base_url = ConfigUtil.get_base_url()

    @classmethod
    def set_token(cls, token):
        cls.token = token

    @classmethod
    def send_request(cls, method, url, **kwargs):
        headers = kwargs.get("headers", {})

        if cls.token:
            headers["Cookie"] = f"token={cls.token}"

        kwargs["headers"] = headers

        # 👇 拼接完整URL
        full_url = cls.base_url + url

        # 👇 日志输出
        logger.info(f"请求方式: {method}")
        logger.info(f"请求地址: {full_url}")
        logger.info(f"请求参数: {kwargs}")

        res = requests.request(method=method, url=full_url, **kwargs)

        logger.info(f"响应状态码: {res.status_code}")
        logger.info(f"响应结果: {res.text}")

        return res

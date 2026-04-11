from common.request_util import RequestUtil


def login(data):
    res = RequestUtil.send_request(method="POST", url="/auth", json=data)
    return res

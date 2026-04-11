from common.request_util import RequestUtil


def create_booking(method, url, json, headers=None):
    res = RequestUtil().send_request(method=method, url=url, json=json, headers=headers)
    return res

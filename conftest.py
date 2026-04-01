import pytest
from common.request_util import RequestUtil

# from common.yaml_util import YamlUtil


@pytest.fixture(scope="session", autouse=True)
def login():
    method = "post"
    url = "/auth"
    json = {"username": "admin", "password": "password123"}

    res = RequestUtil.send_request(method=method, url=url, json=json)

    token = res.json().get("token")
    # print("Token：", token)

    RequestUtil.set_token(token)

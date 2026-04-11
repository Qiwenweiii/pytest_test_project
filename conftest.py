import pytest
from api.login_api import login
from common.request_util import RequestUtil

# from common.yaml_util import YamlUtil


@pytest.fixture(scope="session", autouse=True)
def token():
    json = {"username": "admin", "password": "password123"}

    res = login(json)

    token = res.json().get("token")
    # print("Token：", token)

    RequestUtil.set_token(token)

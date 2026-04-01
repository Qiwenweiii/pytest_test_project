import pytest
from common.yaml_util import YamlUtil
from common.request_util import RequestUtil
from utils.assert_util import AssertUtil


data = YamlUtil.read_yaml("data", "login_data.yaml")


@pytest.mark.login
@pytest.mark.parametrize("case", data, ids=[item["name"] for item in data])
def test_login(case):
    url = "/auth"

    res = RequestUtil.send_request(method="post", url=url, json=case["data"])

    res_json = res.json()

    # print("\n用例名称:", case["name"])

    # 状态码断言
    # assert res.status_code == case["expect_code"]
    AssertUtil.assert_code(res, case["expect_code"])

    # 关键字段断言
    if case["expect_key"] == "token":
        # assert "token" in res_json
        # assert res_json["token"] is not None
        AssertUtil.assert_in("token", res_json)
        AssertUtil.assert_not_none(res_json["token"])
    else:
        # assert case["expect_key"] in res_json
        AssertUtil.assert_in(case["expect_key"], res_json)

    # if "token" in res_json:
    #     token = res.json().get("token")
    #     print(token)

import pytest
from common.request_util import RequestUtil
from common.yaml_util import YamlUtil
from utils.assert_util import AssertUtil

data = YamlUtil.read_yaml("data", "create_booking_data.yaml")


@pytest.mark.booking
@pytest.mark.parametrize("case", data)
def test_create_booking(case):
    response = RequestUtil().send_request(
        method=case["method"],
        url=case["url"],
        json=case["data"],
        headers=case.get("headers", {}),
    )

    # assert response.status_code == 200
    AssertUtil.assert_code(response, 200)
    AssertUtil.assert_in("bookingid", response.json())

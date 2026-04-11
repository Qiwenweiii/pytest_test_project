class AssertUtil:

    @staticmethod
    def assert_code(res, expected_code):
        actual_code = res.status_code
        assert (
            actual_code == expected_code
        ), f"状态码断言失败: 实际={actual_code}, 期望={expected_code}"

    @staticmethod
    def assert_in(key, res_json):
        assert key in res_json, f"字段断言失败: {key} 不在响应中, 实际={res_json}"

    @staticmethod
    def assert_equal(actual, expected):
        assert actual == expected, f"值断言失败: 实际={actual}, 期望={expected}"

    @staticmethod
    def assert_not_none(value):
        assert value is not None, f"断言失败: 值为None"

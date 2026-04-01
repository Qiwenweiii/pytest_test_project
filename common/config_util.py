from common.yaml_util import YamlUtil


class ConfigUtil:
    @staticmethod
    def get_base_url():
        config = YamlUtil.read_yaml("config", "config.yaml")
        env = config["env"]

        env_data = YamlUtil.read_yaml("config", "env.yaml")

        return env_data[env]["base_url"]

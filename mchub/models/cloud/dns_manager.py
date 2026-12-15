from ...configuration import get_config


class DnsManager:
    """List configured domains and look up DNS provider environment variables."""

    def __init__(self, domain):
        self.domain = domain
        self.provider = get_config()["domains"][domain].get("dns_provider")

    @staticmethod
    def get_available_domains():
        return list(get_config()["domains"].keys())

    def get_dns_provider(self):
        return self.provider

    def get_environment_variables(self):
        if self.provider:
            return get_config()["dns_providers"][self.provider]["environment_variables"]
        else:
            return {}

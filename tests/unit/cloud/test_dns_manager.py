import pytest

from ...mocks.configuration.config_mock import (
    config_auth_none_mock as config_mock,
)


def test_initialize_disallowed_domain():
    from mchub.models.cloud.dns_manager import DnsManager

    with pytest.raises(KeyError):
        DnsManager("invalid.com")


def test_get_available_domains():
    from mchub.models.cloud.dns_manager import DnsManager

    assert [
        "magic-castle.cloud",
        "mc.ca",
    ] == DnsManager.get_available_domains()


def test_get_environment_variables_with_dns_provider():
    from mchub.models.cloud.dns_manager import DnsManager

    assert DnsManager("magic-castle.cloud").get_environment_variables() == {
        "CLOUDFLARE_API_TOKEN": "EXAMPLE_TOKEN",
        "CLOUDFLARE_ZONE_API_TOKEN": "EXAMPLE_TOKEN",
        "CLOUDFLARE_DNS_API_TOKEN": "EXAMPLE_TOKEN",
    }
    assert DnsManager("mc.ca").get_environment_variables() == {
        "GOOGLE_CREDENTIALS": "/home/mcu/credentials/gcloud-service-account.json",
        "GCE_SERVICE_ACCOUNT_FILE": "/home/mcu/credentials/gcloud-service-account.json",
    }

from typing import assert_type

from rest_framework.settings import api_settings


# case: test_default_throttle_rates_are_rate_strings
def check_default_throttle_rates() -> None:
    assert_type(api_settings.DEFAULT_THROTTLE_RATES, dict[str, str | None])

from collections.abc import Iterable, Sequence
from typing import Any, TypeAlias

from django.urls.resolvers import URLPattern, URLResolver

_AnyURL: TypeAlias = URLPattern | URLResolver

def apply_suffix_patterns(
    urlpatterns: Iterable[_AnyURL],
    suffix_pattern: str,
    suffix_required: bool,
    suffix_route: str | None = ...,
) -> list[URLResolver | URLPattern]: ...

# `Any` instead of `URLResolver`: lets the result be assigned back to a `list[URLPattern]`.
def format_suffix_patterns(
    urlpatterns: Iterable[_AnyURL],
    suffix_required: bool = ...,
    allowed: Sequence[str] | None = ...,
) -> list[URLPattern | Any]: ...

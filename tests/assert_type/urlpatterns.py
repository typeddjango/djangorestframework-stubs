from typing import Any, assert_type

from django.urls import URLPattern, URLResolver, include, path
from rest_framework.routers import DefaultRouter
from rest_framework.urlpatterns import format_suffix_patterns
from rest_framework.views import APIView

view = APIView.as_view()
router = DefaultRouter()


# case: test_format_suffix_patterns_reassign
def add_suffixes(urlpatterns: list[URLPattern]) -> list[URLPattern]:
    urlpatterns = format_suffix_patterns(urlpatterns)
    urlpatterns += format_suffix_patterns([path("c/", view)], allowed=["json"])
    return urlpatterns


# case: test_format_suffix_patterns_extend_result
extended = format_suffix_patterns([path("a/", view)])
assert_type(extended, list[URLPattern | Any])
extended += router.urls
extended.append(path("b/", include("b.urls")))

# case: test_format_suffix_patterns_mixed_list
format_suffix_patterns([path("a/", view), path("b/", include("b.urls"))])
format_suffix_patterns(router.urls)

# case: test_format_suffix_patterns_annotated_target
annotated: list[URLPattern | URLResolver] = format_suffix_patterns([path("a/", view)])

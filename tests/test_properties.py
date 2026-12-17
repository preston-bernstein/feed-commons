"""Property tests: the normalizing rules hold for any input."""

import calendar
from datetime import UTC, datetime

import pytest
from hypothesis import given
from hypothesis import strategies as st

from feed_commons.errors import PollError
from feed_commons.fetch import validate_https_url
from feed_commons.normalize import (
    normalize_entry,
    normalize_pub_date,
    resolve_guid,
    strip_html_and_truncate,
)

_TEXT = st.text(max_size=60)
_HOSTS = st.from_regex(r"[a-z][a-z0-9]{0,15}(\.[a-z]{2,5})+", fullmatch=True)


@given(text=_TEXT, limit=st.integers(min_value=0, max_value=80))
def test_an_excerpt_never_exceeds_its_limit(text: str, limit: int) -> None:
    assert len(strip_html_and_truncate(text, limit)) <= limit


@given(text=_TEXT, limit=st.integers(min_value=0, max_value=80))
def test_an_excerpt_is_a_prefix_of_the_full_text(text: str, limit: int) -> None:
    whole = strip_html_and_truncate(text, 10_000)
    assert whole.startswith(strip_html_and_truncate(text, limit))


@given(raw_id=_TEXT, link=_TEXT)
def test_a_guid_is_the_trimmed_id_or_else_the_link(raw_id: str, link: str) -> None:
    guid = resolve_guid({"id": raw_id}, link)
    assert guid == (raw_id.strip() or link)


@given(stamp=st.integers(min_value=0, max_value=4_000_000_000))
def test_a_parsed_date_round_trips_to_the_same_instant(stamp: int) -> None:
    entry = {"published_parsed": datetime.fromtimestamp(stamp, tz=UTC).timetuple()}
    result = normalize_pub_date(entry)
    assert result is not None
    parsed = datetime.fromisoformat(result)
    assert parsed.utcoffset() is not None
    assert calendar.timegm(parsed.utctimetuple()) == stamp


@given(title=_TEXT, link=_TEXT)
def test_an_entry_without_a_title_or_link_is_skipped(title: str, link: str) -> None:
    item = normalize_entry({"title": title, "link": link}, 100)
    assert (item is None) == (not title.strip() or not link.strip())


@given(host=_HOSTS, scheme=st.sampled_from(["http", "ftp", "file", "javascript"]))
def test_only_an_https_url_with_a_host_is_accepted(host: str, scheme: str) -> None:
    validate_https_url(f"https://{host}/feed.xml")
    with pytest.raises(PollError) as exc_info:
        validate_https_url(f"{scheme}://{host}/feed.xml")
    assert exc_info.value.code == "invalid_url"

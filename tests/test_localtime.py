from datetime import UTC, date, datetime

from cmr_leads.ads.web import resolve_period
from cmr_leads.localtime import to_ar, today_ar


def test_night_of_the_last_day_is_still_this_month_in_argentina():
    # 30/11 a las 22 h en Argentina = 01/12 a la 01 h en UTC (la hora de Vercel).
    utc_now = datetime(2026, 12, 1, 1, 0, tzinfo=UTC)
    today = today_ar(utc_now)
    assert today == date(2026, 11, 30)
    assert resolve_period("mes", "", "", today) == ("mes", date(2026, 11, 1), date(2026, 11, 30))


def test_stored_utc_times_are_shown_in_argentina():
    assert to_ar(datetime(2026, 12, 1, 1, 0)).strftime("%d/%m/%Y %H:%M") == "30/11/2026 22:00"
    assert to_ar(None) is None

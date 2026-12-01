"""Fecha y hora de Argentina.

Vercel corre en UTC: entre las 21 y las 24 de acá, `date.today()` ya da el día siguiente (y el
último día del mes, "este mes" pasaba a ser el mes que viene). Argentina es UTC−3 todo el año
(sin horario de verano), así que alcanza con un desfase fijo y no hace falta instalar `tzdata`.
"""

from datetime import UTC, date, datetime, timedelta, timezone

ARGENTINA = timezone(timedelta(hours=-3), "ART")


def now_ar(utc_now: datetime | None = None) -> datetime:
    return (utc_now or datetime.now(UTC)).astimezone(ARGENTINA)


def today_ar(utc_now: datetime | None = None) -> date:
    """Hoy en Argentina (no en la hora del servidor)."""
    return now_ar(utc_now).date()


def to_ar(value: datetime | None) -> datetime | None:
    """Fecha guardada en UTC sin zona (como `utcnow()`) → hora de Argentina."""
    if value is None:
        return None
    if value.tzinfo is None:
        value = value.replace(tzinfo=UTC)
    return value.astimezone(ARGENTINA)

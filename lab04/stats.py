import math


def parse_record(line: str):
    parts = line.split(";")
    if len(parts) != 3:
        raise ValueError(f"Ожидалось 3 поля, получено {len(parts)}")

    city = parts[0].strip()
    temp_raw = parts[1].strip().replace(",", ".")
    date = parts[2].strip()

    if not city:
        raise ValueError("Пустое название города")
    if not date:
        raise ValueError("Пустая дата")

    try:
        temp = float(temp_raw)
    except ValueError as exc:
        raise ValueError("Некорректная температура") from exc

    if math.isnan(temp) or math.isinf(temp):
        raise ValueError("Недопустимое значение температуры")

    return {
        "city": city,
        "temperature": temp,
        "date": date,
    }


def read_valid(lines: list[str]):
    records: list[dict] = []
    for line in lines:
        if not line.strip():
            continue
        try:
            records.append(parse_record(line))
        except ValueError:
            continue
    return records


def _extract_temp(rec: dict) -> float:
    if "temperature" in rec:
        return float(rec["temperature"])
    if "temp" in rec:
        return float(rec["temp"])
    raise KeyError("temperature")


def average_by_city(records: list[dict]):
    totals: dict[str, float] = {}
    counts: dict[str, int] = {}

    for rec in records:
        city = rec["city"]
        temp = _extract_temp(rec)
        totals[city] = totals.get(city, 0.0) + temp
        counts[city] = counts.get(city, 0) + 1

    return {city: round(totals[city] / counts[city], 1) for city in totals}


def warmest_city(records: list[dict]):
    if not records:
        raise ValueError("Нет корректных записей")

    averages = average_by_city(records)
    best_city = ""
    best_avg = float("-inf")

    for city, avg in averages.items():
        if avg > best_avg or (avg == best_avg and city < best_city):
            best_city = city
            best_avg = avg

    return best_city

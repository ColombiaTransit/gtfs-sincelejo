"""Check the built feed and print the release notes in Markdown."""
import csv
import io
import json
import sys
import zipfile
from collections import defaultdict
from pathlib import Path


def main(directory):
    notices = json.loads((directory / "validation/report.json").read_text())["notices"]
    count = lambda level: sum(n.get("totalNotices", 0) for n in notices if n.get("severity") == level)
    if count("ERROR"):
        raise SystemExit("Validator errors; refusing release")
    with zipfile.ZipFile(directory / "gtfs-sincelejo.zip") as z:
        rows = lambda name: list(csv.DictReader(io.StringIO(z.read(name + ".txt").decode())))
        stops, info, bands = rows("stops"), rows("feed_info")[0], rows("frequencies")
    day = lambda d: f"{d[:4]}-{d[4:6]}-{d[6:]}"
    first, last = min(f["start_time"] for f in bands)[:5], max(f["end_time"] for f in bands)[:5]
    headway = " or ".join(sorted({str(int(f["headway_secs"]) // 60) for f in bands}))
    print(f"""GTFS feed for the Ruta del Corazón Verde, the city buses of Sincelejo in Sucre. Unofficial: made by ColombiaTransit, not by the city.

**Only one of the two routes is included.** The city runs a northern and a southern route. The streets of the southern route were not found.

**It is not certain how often the buses run now.** The headway is from September 2025. A column of March 2026 says that buses take longer to come and that some stand still for days. No source from December 2026 was found.

**All stops and passing times are estimates.**

**Download:** https://github.com/ColombiaTransit/gtfs-sincelejo/releases/latest/download/gtfs-sincelejo.zip

| Route | First departure | Last departure | Every |
|---|---|---|---|
| Norte: Brisas de Comfasucre - Cecar, a loop | {first} | {last} | {headway} min |

Valid from {day(info['feed_start_date'])} to {day(info['feed_end_date'])}. {len(stops)} stops. MobilityData validator: errors 0, warnings {count('WARNING')}.

## From published sources

- **Route and hours:** [El Heraldo](https://www.elheraldo.co/sucre/2025/09/01/este-lunes-1-de-septiembre-empieza-a-operar-el-transporte-publico-masivo-de-pasajeros-en-sincelejo/) of 1 September 2025 names the places and streets in order. The service runs from 04:00 to 23:00.
- **Headway:** about 15 minutes, in a [message of the city](https://alcaldiadesincelejo.gov.co/NuestraAlcaldia/SaladePrensa/Paginas/CIUDADANOS-RESPONDEN-POSITIVAMENTE-A-LA-RUTA-DEL-CORAZ%C3%93N-VERDE-EN-SU-PRIMER-D%C3%8DA.aspx) about the first day.
- **Later in 2026:** a [column of March](https://elintervencionista.com/mas-que-buses-el-reto-de-sostener-un-sistema-publico/) with complaints about the service, and an [article of November](https://elmeridiano.co/sucre/sincelejo/sincelejo-251-anos-una-ciudad-que-recupera-el-orgullo-y-mira-al-futuro-pga4m6) that names the system as an achievement.

## Assumptions

- **Streets between the named places:** the shortest way that respects one-way streets. The newspaper names Calle El Comercio, but its number was not found, so the way through the centre is uncertain.
- **Cecar:** the bus turns about 700 metres after Cecar, at the first turning point in OpenStreetMap.
- **Last departure:** 22:00, so that the last bus is back soon after 23:00.
- **Weekends:** the same service every day. No source says anything about Sundays and public holidays.
- **Travel time:** 75 minutes for the loop, at 17 km/h.
- **Bus stops:** placed near street crossings and known places, about every 300 metres. No list of stops was found.

**Not included:** the southern route and fares. The routes 1 to 9 of Metro Sabanas in some travel apps belong to an earlier system.

Corrections are welcome as an [issue](https://github.com/ColombiaTransit/gtfs-sincelejo/issues), in Spanish or English. A map of the southern route would help most. [PROVENANCE.md](https://github.com/ColombiaTransit/gtfs-sincelejo/blob/main/data/PROVENANCE.md) describes how the data was made.

Lines, stops and stop names contain data © OpenStreetMap contributors, available under the [ODbL](https://www.openstreetmap.org/copyright).

> **En español:** feed no oficial. Solo incluye la ruta norte de la Ruta del Corazón Verde; falta la ruta sur. El recorrido, el horario y la frecuencia son de septiembre de 2025 y pueden haber cambiado. El servicio de fines de semana es una suposición. Los paraderos y las horas de paso son aproximados.""")


if __name__ == "__main__":
    main(Path(sys.argv[1]))

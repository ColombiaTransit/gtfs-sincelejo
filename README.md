# GTFS Sincelejo

GTFS feed for the Ruta del Corazón Verde, the city buses of Sincelejo, Sucre, Colombia.

**Download:** https://github.com/ColombiaTransit/gtfs-sincelejo/releases/latest/download/gtfs-sincelejo.zip

This feed is unofficial and not complete: it has only one of the two routes, the one that the city calls *Salida Derecha*. The hours and headway are from September 2025. All stops and passing times are estimates. The [release notes](https://github.com/ColombiaTransit/gtfs-sincelejo/releases/latest) list all assumptions.

## Building and releasing

```sh
pip install 'holidays>=0.60,<1'
python scripts/build_gtfs.py
```

This writes `build/gtfs-sincelejo.zip` from the tables in `data/`. The calendar covers three months from the build date; use `--start` for another date. [PROVENANCE.md](data/PROVENANCE.md) describes every table and how it was made.

*Build and validate GTFS* does the same with tests and the MobilityData validator. *Release GTFS* publishes the feed when the data or scripts change on `main`, and every month to extend the calendar. The download address stays the same.

## Research

- [What is known about both routes](research/routes.md)

## Next steps

- Find the streets of the other route. The city may have a card for it like the one for *Salida Derecha*.
- Check the current headway and the service on Sundays.
- Find the list of stops.

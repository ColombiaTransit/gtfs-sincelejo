# Where the data comes from

Made on 23 December 2026 from:

- **Route card of the municipality, *Salida Derecha*:** the streets in order. Undated, received as an image on 23 December 2026.
- **El Heraldo, 1 September 2025:** the hours, and the same route in words.
- **Municipality of Sincelejo, 1 September 2025:** the headway. The website did not answer, so the text was read through a search engine.
- **OpenStreetMap:** streets, crossings, landmarks and neighbourhoods.

The sources are listed in [routes.md](../research/routes.md).

| File | Contents |
|---|---|
| `routes.csv` | Routes |
| `stops.csv` | Stops. `i-…` is a known place on the route, `e-…` is an estimate |
| `patterns.csv` | Stop order, with the distance along the line in metres, the run time in seconds and the headsign |
| `shapes.csv` | Route lines |
| `service.csv` | Service hours and headway per day type |

## How it was made

- **Line:** the best path over the streets through the streets on the card. It is 21.5 km long. No part goes against a one-way street.
- **Avenida Argelia and Avenida Alfonso López** are both Calle 32, according to the [closed streets of January 2024](https://www.elheraldo.co/sucre/2024/01/15/sucre-sincelejo-se-alista-para-la-gran-cabalgata-del-20-de-enero-1062673/). Old bus routes in OpenStreetMap follow the same street.
- **Travel time:** 17 km/h, an estimate.
- **Stops:** at known places and just before crossings, 200 to 460 metres apart. There are no stops on the part of the Troncal where the bus only turns.
- **Names:** the place, or the crossing. A landmark is in brackets when it is close.

# Where the data comes from

Made on 23 December 2026 from:

- **Route cards of the municipality, *Salida Derecha* and *Salida Izquierda*:** the streets in order and a small map. Published on 31 August 2025: Derecha on [Instagram](https://www.instagram.com/p/DOChEYEjdui/), Izquierda with the [message of the municipality](https://www.alcaldiadesincelejo.gov.co/NuestraAlcaldia/SaladePrensa/Paginas/ESTE-LUNES,-ARRANCAN-LAS-BUSETAS-POR-LA-RUTA-DEL-CORAZ%C3%93N-VERDE-PARA-TRANSPORTAR-A-TODOS-LOS-CIUDADANOS.aspx). Both were received as images on 23 December 2026.
- **El Heraldo, 1 September 2025:** the hours, and the route to Cecar in words.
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

- **Lines:** the best path through the streets on the cards. The bends of the small maps were converted to coordinates to choose between nearby streets. Derecha is 22.3 km long and Izquierda 21.1 km, together 43.4 km. The municipality gives "more than 44 kilometres" for the routes. No part goes against a one-way street.
- **Avenida Argelia and Avenida Alfonso López** are both Calle 32, according to the [closed streets of January 2024](https://www.elheraldo.co/sucre/2024/01/15/sucre-sincelejo-se-alista-para-la-gran-cabalgata-del-20-de-enero-1062673/). Old bus routes in OpenStreetMap follow the same street.
- **Travel time:** 17 km/h, an estimate.
- **Stops:** at known places and just before crossings, 200 to 460 metres apart. There are no stops on the part of the Troncal where the bus only turns.
- **Names:** the place, or the crossing. A landmark is in brackets when it is close.

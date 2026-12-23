import csv
import math
import sys
import unittest
from collections import defaultdict
from datetime import date
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import build_gtfs as b


def dist(a, c):
    return math.hypot((a[0] - c[0]) * 110600, (a[1] - c[1]) * 109845)

LINES, PATTERNS = 2, 2


class FeedTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.t = b.build(date(2026, 12, 22))
        cls.stops = {s["stop_id"]: (float(s["stop_lat"]), float(s["stop_lon"])) for s in cls.t["stops"]}
        cls.lines, cls.patterns = defaultdict(list), defaultdict(list)
        for p in cls.t["shapes"]:
            cls.lines[p["shape_id"]].append((float(p["shape_dist_traveled"]), float(p["shape_pt_lat"]), float(p["shape_pt_lon"])))
        for r in b.read("patterns"):
            cls.patterns[r["pattern_id"]].append((r["stop_id"], float(r["shape_dist_traveled"])))

    def test_counts(self):
        self.assertEqual((len(self.t["routes"]), len(self.patterns), len(self.lines)), (LINES, PATTERNS, PATTERNS))
        self.assertEqual({s["stop_id"] for s in self.t["stop_times"]}, set(self.stops))
        for pid, stops in self.patterns.items():
            self.assertGreaterEqual(len(stops), 25, pid)

    def test_stops_lie_on_their_line(self):
        for pid, stops in self.patterns.items():
            line = self.lines[pid]
            for sid, s in stops:
                i = max(1, next((i for i, p in enumerate(line) if p[0] >= s), len(line) - 1))
                p, q = line[i - 1], line[i]
                f = (s - p[0]) / ((q[0] - p[0]) or 1)
                self.assertLess(dist((p[1] + f * (q[1] - p[1]), p[2] + f * (q[2] - p[2])), self.stops[sid]), 61, (pid, sid))

    def test_distances_match_the_line(self):
        for pid, line in self.lines.items():
            for p, q in zip(line, line[1:]):
                self.assertLess(abs(dist(p[1:], q[1:]) - (q[0] - p[0])), 3, pid)
            for (_, x), (_, y) in zip(self.patterns[pid], self.patterns[pid][1:]):
                self.assertGreater(y, x, pid)

    def test_both_routes_are_loops(self):
        for pid, stops in self.patterns.items():
            self.assertEqual(stops[0][0], stops[-1][0], pid)
            self.assertTrue(all(x[0] != y[0] for x, y in zip(stops, stops[1:])), pid)
        for pid, far in (("derecha", "Cecar"), ("izquierda", "El Progreso")):
            signs = [r["headsign"] for r in b.read("patterns") if r["pattern_id"] == pid]
            self.assertEqual(list(dict.fromkeys(signs)), [far, "Brisas de Comfasucre"])

    def test_places_of_the_city_are_in_order(self):
        # Order of the two route cards of the municipality.
        cards = {
            "derecha": [(9.27906, -75.40891), (9.29357, -75.39420), (9.29727, -75.39420), (9.30098, -75.39548), (9.30154, -75.39208),
                        (9.30245, -75.38524), (9.30810, -75.36225), (9.30800, -75.36845), (9.31176, -75.36954), (9.30847, -75.37887),
                        (9.31263, -75.37967), (9.31418, -75.38132), (9.31223, -75.38315), (9.31344, -75.38402), (9.31039, -75.38833),
                        (9.31512, -75.38958), (9.31680, -75.39410), (9.31560, -75.39710), (9.30970, -75.39850), (9.30430, -75.39580),
                        (9.30310, -75.39840), (9.29670, -75.39520), (9.29320, -75.39810), (9.28850, -75.39920), (9.28187, -75.40944),
                        (9.27906, -75.41164)],
            "izquierda": [(9.28844, -75.41126), (9.29342, -75.40987), (9.29744, -75.40968), (9.29715, -75.41188), (9.30013, -75.41175),
                          (9.30840, -75.40830), (9.30706, -75.39867), (9.30093, -75.39611), (9.30210, -75.38790), (9.29459, -75.38342),
                          (9.28970, -75.38370), (9.29350, -75.39100), (9.29920, -75.38090), (9.29960, -75.38385), (9.29795, -75.39309),
                          (9.30346, -75.39420), (9.30820, -75.39980), (9.30830, -75.40650), (9.31250, -75.41260), (9.30013, -75.41175),
                          (9.29715, -75.41188), (9.29004, -75.40936), (9.28416, -75.40734), (9.27906, -75.40891), (9.27906, -75.41164)]}
        for pid, places in cards.items():
            last = -1
            for place in places:
                found = [p[0] for p in self.lines[pid] if p[0] > last and dist(p[1:], place) < 90]
                self.assertTrue(found, (pid, place))
                last = found[0]

    def test_buses_follow_the_one_way_streets_in_the_centre(self):
        # Carrera 17 runs south, Carrera 18 north, Calle 23 east.
        streets = [((9.30160, -75.39620), (9.29357, -75.39420)), ((9.29727, -75.39420), (9.29900, -75.39517)),
                   ((9.30134, -75.39370), (9.30215, -75.39030))]
        seen = 0
        for pid, line in self.lines.items():
            for p, q in zip(line, line[1:]):
                m = ((p[1] + q[1]) / 2, (p[2] + q[2]) / 2)
                for a, c in streets:
                    d = ((c[0] - a[0]) / dist(a, c), (c[1] - a[1]) / dist(a, c))
                    along = (m[0] - a[0]) * 110600 * d[0] * 110600 + (m[1] - a[1]) * 109845 * d[1] * 109845
                    across = abs((m[0] - a[0]) * 110600 * d[1] * 109845 - (m[1] - a[1]) * 109845 * d[0] * 110600)
                    move = (q[1] - p[1]) * 110600 * d[0] * 110600 + (q[2] - p[2]) * 109845 * d[1] * 109845
                    if 30 < along < dist(a, c) - 30 and across < 15 and abs(move) > max(25, 0.9 * dist(p[1:], q[1:])):
                        seen += 1
                        self.assertGreater(move, 0, (pid, m))
        self.assertGreater(seen, 3)

    def test_stops_are_on_the_right_hand_side(self):
        right = total = 0
        for pid, stops in self.patterns.items():
            line = self.lines[pid]
            for sid, s in stops[1:-1]:
                i = max(1, next((i for i, p in enumerate(line) if p[0] >= s), len(line) - 1))
                p, q, x = line[i - 1], line[i], self.stops[sid]
                cross = ((q[2] - p[2]) * (x[0] - p[1]) - (q[1] - p[1]) * (x[1] - p[2]))
                right += cross < 0
                total += 1
        self.assertGreater(right / total, 0.85)

    def test_every_route_carries_a_warning(self):
        self.assertTrue(all("2025" in r["route_desc"] for r in self.t["routes"]))

    def test_public_names(self):
        for s in self.t["stops"]:
            self.assertNotRegex(s["stop_name"].lower(), r"^$|paradero|estimada|rural$|t[eé]cnico")

    def test_no_gaps_or_detours_between_stops(self):
        for pid, stops in self.patterns.items():
            for (a, x), (c, y) in zip(stops, stops[1:]):
                # After La Concepción the bus passes Cecar and turns 700 metres further on.
                self.assertLess(y - x, 1700 if c == "i-cecar-1" else 500, (pid, a, c))

    def test_speeds_are_plausible(self):
        last = {}
        for r in b.read("patterns"):
            last[r["pattern_id"]] = float(r["shape_dist_traveled"]) / max(1, int(r["run_seconds"])) * 3.6
        for pid, speed in last.items():
            self.assertTrue(11 < speed < 25, (pid, speed))

    def test_frequencies_and_calendar(self):
        last = {}
        for f in self.t["frequencies"]:
            self.assertLess(f["start_time"], f["end_time"])
            self.assertGreaterEqual(f["start_time"], last.get(f["trip_id"], ""))
            last[f["trip_id"]] = f["end_time"]
        added = {r["date"] for r in self.t["calendar_dates"] if r["exception_type"] == 1}
        self.assertEqual(added, {"20261225", "20270101", "20270111"})


if __name__ == "__main__":
    unittest.main()

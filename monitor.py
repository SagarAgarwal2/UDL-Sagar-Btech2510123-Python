import datetime
import queue
import random
import sys
import threading
import time
from collections import deque
from dataclasses import dataclass, field


SENSOR_HZ       = 10          # readings per second
RUN_DURATION    = int(sys.argv[1]) if len(sys.argv) > 1 else 20
WINDOW_SIZE     = 10
THRESHOLD_HIGH  = 3000
THRESHOLD_LOW   = 500


@dataclass
class Stats:
    total:    int   = 0
    total_sum: float = 0.0
    warnings: int   = 0
    min_val:  int   = field(default=float("inf"))
    max_val:  int   = field(default=float("-inf"))

    def update(self, value: int) -> None:
        self.total     += 1
        self.total_sum += value
        self.min_val    = min(self.min_val, value)
        self.max_val    = max(self.max_val, value)

    @property
    def overall_avg(self) -> float:
        return self.total_sum / self.total if self.total else 0.0

    @property
    def warning_rate(self) -> float:
        return (self.warnings / self.total * 100) if self.total else 0.0


def encode(value: int) -> tuple[int, int]:
    return value >> 8, value & 0xFF


def decode(high: int, low: int) -> int:
    return (high << 8) | low


def sensor(q: queue.Queue, stop: threading.Event) -> None:
    interval = 1.0 / SENSOR_HZ
    while not stop.is_set():
        q.put(encode(random.randint(0, 4095)))
        time.sleep(interval)


def monitor(q: queue.Queue, stop: threading.Event, stats: Stats) -> None:
    window = deque(maxlen=WINDOW_SIZE)

    while not stop.is_set() or not q.empty():
        try:
            high, low = q.get(timeout=0.2)
        except queue.Empty:
            continue

        value = decode(high, low)
        stats.update(value)
        window.append(value)

        avg = sum(window) / len(window)
        if avg > THRESHOLD_HIGH or avg < THRESHOLD_LOW:
            stats.warnings += 1
            ts = datetime.datetime.now().strftime("%H:%M:%S.%f")[:-3]
            label = "too high!" if avg > THRESHOLD_HIGH else "too low!"
            print(f"  [{ts}]  WARNING: Running avg = {avg:.1f} - {label}")


def main() -> None:
    stats     = Stats()
    q         = queue.Queue()
    stop      = threading.Event()

    t_sensor  = threading.Thread(target=sensor,  args=(q, stop),        daemon=True)
    t_monitor = threading.Thread(target=monitor, args=(q, stop, stats),  daemon=True)

    print("=" * 55)
    print("  Real-Time Sensor Monitor  (20-second simulation)")
    print("=" * 55)
    print(f"  Thresholds  →  Low: {THRESHOLD_LOW}   High: {THRESHOLD_HIGH}")
    print(f"  Window size →  Last {WINDOW_SIZE} values")
    print("-" * 55)

    t_sensor.start()
    t_monitor.start()

    time.sleep(RUN_DURATION)
    stop.set()

    t_sensor.join()
    t_monitor.join()

    print("-" * 55)
    print(f"  Total values received : {stats.total}")
    print(f"  Overall average       : {stats.overall_avg:.1f}")
    print(f"  Min / Max             : {stats.min_val} / {stats.max_val}")
    print(f"  Threshold warnings    : {stats.warnings}  ({stats.warning_rate:.1f}%)")
    print("=" * 55)


if __name__ == "__main__":
    main()
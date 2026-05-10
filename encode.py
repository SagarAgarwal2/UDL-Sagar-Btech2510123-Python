import random
import sys


def encode(value: int) -> tuple[int, int]:
    if not (0 <= value <= 4095):
        raise ValueError(f"value {value} out of range [0, 4095]")
    return value >> 8, value & 0xFF


def decode(high: int, low: int) -> int:
    if not (0 <= high <= 15):
        raise ValueError(f"high byte {high} out of range [0, 15]")
    if not (0 <= low <= 255):
        raise ValueError(f"low byte {low} out of range [0, 255]")
    return (high << 8) | low


def run_tests(n: int = 10) -> None:
    samples = random.sample(range(4096), n)
    passed  = 0

    print("=" * 55)
    print(f"  Encode → Decode Test  ({n} random values, range 0–4095)")
    print("=" * 55)

    for val in samples:
        high, low = encode(val)
        result    = decode(high, low)
        ok        = result == val

        print(
            f"Original: {val:>4}  →  "
            f"High: {high:>3}, Low: {low:>3}  →  "
            f"Decoded: {result:>4}  {'✓' if ok else '✗'}"
        )
        assert ok, f"round-trip failed for {val}"
        passed += ok

    print("-" * 55)
    print("All 10 tests passed ✓" if passed == n else "Some tests FAILED ✗")
    print(f"  Min tested: {min(samples)}  |  Max tested: {max(samples)}")
    print("=" * 55)


if __name__ == "__main__":
    n = int(sys.argv[1]) if len(sys.argv) > 1 else 10
    run_tests(n)
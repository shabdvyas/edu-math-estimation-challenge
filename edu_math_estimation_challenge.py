"""Math Estimation Challenge - round smartly and score your estimates."""
import math
import random


def round_to(value, places):
    """Round to a given number of significant figures."""
    if value == 0:
        return 0.0
    digits = places - 1 - math.floor(math.log10(abs(value)))
    return round(value, digits)


def front_end(value):
    """Keep only the leading digit, e.g. 487 -> 400, 0.63 -> 0.6."""
    return round_to(value, 1)


def compatible_numbers(a, b):
    """Round a division pair to numbers that divide cleanly."""
    divisor = front_end(b)
    quotient = round(a / divisor)
    return quotient * divisor, divisor, quotient


def estimate_sum(numbers, sig_figs=1):
    return sum(round_to(n, sig_figs) for n in numbers)


def estimate_product(a, b, sig_figs=1):
    return round_to(a, sig_figs) * round_to(b, sig_figs)


def percent_error(estimate, actual):
    if actual == 0:
        raise ValueError("actual value cannot be zero")
    return abs(estimate - actual) / abs(actual) * 100


def score_estimate(estimate, actual):
    """100 points for exact, losing points as percent error grows."""
    error = percent_error(estimate, actual)
    if error <= 1:
        points, verdict = 100, "spot on"
    elif error <= 5:
        points, verdict = 90, "excellent estimate"
    elif error <= 10:
        points, verdict = 75, "good estimate"
    elif error <= 20:
        points, verdict = 50, "rough but reasonable"
    elif error <= 40:
        points, verdict = 25, "too far off - round less aggressively"
    else:
        points, verdict = 0, "way off - check place value"
    return points, round(error, 2), verdict


def make_challenges(count=6, seed=8):
    rng = random.Random(seed)
    challenges = []
    for _ in range(count):
        kind = rng.choice(["product", "sum", "quotient", "percent"])
        if kind == "product":
            a, b = rng.randint(21, 989), rng.randint(12, 96)
            challenges.append((f"Estimate {a} x {b}", a * b,
                               estimate_product(a, b)))
        elif kind == "sum":
            numbers = [rng.randint(105, 995) for _ in range(3)]
            challenges.append((f"Estimate {' + '.join(map(str, numbers))}",
                               sum(numbers), estimate_sum(numbers)))
        elif kind == "quotient":
            a, b = rng.randint(400, 9000), rng.randint(21, 89)
            _, _, quotient = compatible_numbers(a, b)
            challenges.append((f"Estimate {a} / {b}", a / b, quotient))
        else:
            base = rng.choice([240, 360, 480, 750, 1200])
            pct = rng.choice([15, 35, 65, 85])
            challenges.append((f"Estimate {pct}% of {base}", base * pct / 100,
                               round_to(base, 1) * round(pct, -1) / 100))
    return challenges


def shopping_estimate(prices):
    """Round each price to the nearest rupee/dollar to budget quickly."""
    exact = sum(prices)
    rounded = sum(round(p) for p in prices)
    return exact, rounded, round(rounded - exact, 2)


def fermi_population(city_area_km2, density_per_km2):
    """Order-of-magnitude population estimate."""
    raw = city_area_km2 * density_per_km2
    return raw, round_to(raw, 1)


def demo():
    print("Rounding: 487 ->", front_end(487), "| 487 to 2 s.f. ->",
          round_to(487, 2), "| 0.0637 to 1 s.f. ->", round_to(0.0637, 1))
    print("Compatible numbers for 4820 / 61:", compatible_numbers(4820, 61),
          "(true value", round(4820 / 61, 1), ")")
    prices = [49.50, 129.99, 75.25, 199.00, 34.75]
    exact, rounded, diff = shopping_estimate(prices)
    print(f"\nShopping basket {prices}: exact {exact:.2f}, "
          f"quick estimate {rounded}, difference {diff:+.2f}")
    raw, magnitude = fermi_population(1500, 11000)
    print(f"Fermi estimate: 1500 km2 x 11000/km2 = {raw:,} "
          f"(order of magnitude {magnitude:,.0f})")
    print("\nEstimation challenge (model estimates shown):")
    total_points = 0
    for question, actual, estimate in make_challenges():
        points, error, verdict = score_estimate(estimate, actual)
        total_points += points
        print(f"  {question:<28} estimate {estimate:>10,.1f} actual {actual:>10,.1f} "
              f"error {error:>5}% -> {points} pts ({verdict})")
    print(f"Total: {total_points} points")
    print("\nScoring bands check:",
          [score_estimate(est, 1000)[0] for est in [1005, 1060, 1150, 1500]])


if __name__ == "__main__":
    demo()

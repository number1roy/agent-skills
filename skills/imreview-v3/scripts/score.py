"""Compute the advisory score from already adjudicated ratings."""
import argparse

WEIGHTS = (15, 25, 20, 30, 10)


def score(ratings, partial=False, stale=False):
    ratings = tuple("NA" if r == "N/A" else r for r in ratings)
    if len(ratings) != len(WEIGHTS) or any(
        r not in ("0", "1", "2", "3", "NA", "?") for r in ratings
    ):
        raise ValueError("Expected five ratings from 0, 1, 2, 3, NA, ?")
    if partial or stale or "?" in ratings or ratings[0] == "NA":
        return None
    active = [(w, int(r)) for w, r in zip(WEIGHTS, ratings) if r != "NA"]
    if len(active) < 2:
        return None
    weight = sum(w for w, _ in active)
    numerator = 100 * sum(w * r for w, r in active)
    denominator = 3 * weight
    return (2 * numerator + denominator) // (2 * denominator), weight


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("ratings", nargs=5, help="scope correctness validation claims simplicity (0-3, NA or N/A, ?). Require scope plus a substantive dimension.")
    parser.add_argument("--partial", action="store_true")
    parser.add_argument("--stale", action="store_true")
    args = parser.parse_args()
    try:
        result = score(args.ratings, args.partial, args.stale)
    except ValueError as error:
        parser.error(str(error))
    print("withheld" if result is None else "%d/100 (applicable weight %d)" % result)

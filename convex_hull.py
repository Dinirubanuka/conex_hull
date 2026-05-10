import math
import sys
from typing import List, Tuple

Point = Tuple[float, float]

def cross(O: Point, A: Point, B: Point) -> float:
    """
    2D cross product of vectors OA and OB.
    > 0 → counter-clockwise (left turn)
    = 0 → collinear
    < 0 → clockwise (right turn)
    """
    return (A[0] - O[0]) * (B[1] - O[1]) - (A[1] - O[1]) * (B[0] - O[0])


def dist(P1: Point, P2: Point) -> float:
    """Euclidean distance between two points."""
    return math.sqrt((P2[0] - P1[0]) ** 2 + (P2[1] - P1[1]) ** 2)


def convex_hull(points: List[Point]) -> List[Point]:
    """
    Andrew's Monotone Chain algorithm.
    Returns the convex hull in counter-clockwise order.
    Time complexity: O(n log n)
    """
    points = sorted(set(points))  # Remove duplicates and sort lexicographically
    n = len(points)

    if n <= 1:
        return points

    # Build lower hull (left to right)
    lower = []
    for p in points:
        # Remove last point while it makes a clockwise or collinear turn
        while len(lower) >= 2 and cross(lower[-2], lower[-1], p) <= 0:
            lower.pop()
        lower.append(p)

    # Build upper hull (right to left)
    upper = []
    for p in reversed(points):
        while len(upper) >= 2 and cross(upper[-2], upper[-1], p) <= 0:
            upper.pop()
        upper.append(p)

    return lower[:-1] + upper[:-1]


def compute_perimeter(hull: List[Point]) -> float:
    """Sum of Euclidean distances along the convex hull (closed loop)."""
    n = len(hull)
    if n == 0:
        return 0.0
    if n == 1:
        return 0.0
    if n == 2:
        return 2 * dist(hull[0], hull[1])  

    total = 0.0
    for i in range(n):
        total += dist(hull[i], hull[(i + 1) % n])
    return total


def main():
    input_data = sys.stdin.read().split()
    idx = 0

    N = int(input_data[idx]); idx += 1

    points: List[Point] = []

    for _ in range(N):
        x1 = float(input_data[idx]); idx += 1
        y1 = float(input_data[idx]); idx += 1
        x2 = float(input_data[idx]); idx += 1
        y2 = float(input_data[idx]); idx += 1

        # Extract all 4 corners of each rectangle
        points.append((x1, y1))
        points.append((x1, y2))
        points.append((x2, y1))
        points.append((x2, y2))

    hull = convex_hull(points)
    perimeter = compute_perimeter(hull)

    # Print with sufficient precision (at least 10^-6)
    print(f"{perimeter:.10f}")


if __name__ == "__main__":
    main()
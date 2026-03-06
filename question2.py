def get_max_coverage(locations):
    n = len(locations)
    
    if n <= 2:
        return n  # Base case: 2 points always form a line
    
    overall_max = 0

    for i in range(n):
        slopes = {}

        for j in range(i + 1, n):
            dx = locations[j][0] - locations[i][0]
            dy = locations[j][1] - locations[i][1]

            # Handling vertical lines to avoid division by zero
            slope = (dy / dx) if dx != 0 else 'vertical'

            slopes[slope] = slopes.get(slope, 0) + 1

        if slopes:
            # Anchor point + maximum frequency of a specific slope
            current_max = max(slopes.values()) + 1
            overall_max = max(overall_max, current_max)

    return overall_max


# Verification for Example 2
points = [[1, 1], [3, 2], [5, 3], [4, 1], [2, 3], [1, 4]]
print(f"Maximum households covered: {get_max_coverage(points)}")
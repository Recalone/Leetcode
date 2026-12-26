# LeetCode

My solutions to LeetCode problems.

## Problem 11 — Container With Most Water

- **File:** `well.py`
- **Problem:** [Container With Most Water](https://leetcode.com/problems/container-with-most-water/)
- **Description:** Given an array of non-negative heights, choose two lines that, together with the x-axis, form a container that holds the maximum amount of water. Return the maximum water area.

### Why I used a matrix

I used a NumPy matrix because it makes the container and the water area easier for me to visualize. Representing the heights as columns and filling the space between the boundaries helps me understand how the trapped water is formed. My choice of a matrix is mainly for visual understanding, not because it is the most memory-efficient or optimal approach.

### Run

```bash
python well.py
```

This solution uses NumPy. Install it with:

```bash
pip install numpy
```

The program expects comma-separated integer heights as input, for example:

```text
1,8,6,2,5,4,8,3,7
```

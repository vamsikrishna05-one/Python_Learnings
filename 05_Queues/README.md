# Queues

## Recent Counter

Keeps timestamps in a `deque` and removes entries older than 3000 time units. Each timestamp is appended once and removed at most once.

- **Time:** O(n) total
- **Space:** O(n) in the worst case
- **Input:** timestamps in non-decreasing order
- **File:** [Recent_Counter.py](Recent_Counter.py)

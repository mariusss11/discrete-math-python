# Problem 2: Cheapest Flights Within K Stops (no libraries)
# Bellman-Ford limited to k + 1 edges (at most k stops).

# n m (number of cities, number of flights)
# m lines: _from to _price
# _start _destination k (max stops allowed)

# 4 5
# 0 1 100
# 1 2 100
# 2 0 100
# 1 3 600
# 2 3 200
# 0 3 1


INF = float("inf")

n, m = input("Cities, flights: ").split()
n = int(n)
m = int(m)

flights = []
for _ in range(m):
    u, v, price = input("From to price: ").split()
    flights.append((int(u), int(v), int(price)))

start, end, k = input("Start end stops: ").split()
start = int(start)
end = int(end)
k = int(k)

cost = [INF] * n
cost[start] = 0

# Relax all flights k + 1 times (0 stops = 1 flight, k stops = k + 1 flights)
for _ in range(k + 1):
    prev_cost = cost.copy()
    for u, v, price in flights:
        if prev_cost[u] != INF:
            new_cost = prev_cost[u] + price
            if new_cost < cost[v]:
                cost[v] = new_cost

if cost[end] == INF:
    print("no route")
else:
    print(cost[end])

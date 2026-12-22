# Problem 3: Matrix / Social Network Analysis (3.1 - 3.6)

import os
import networkx as nx

DATA_DIR = os.path.dirname(os.path.abspath(__file__))


def read_lines(filename):
    path = os.path.join(DATA_DIR, filename)
    with open(path, "r", encoding="utf-8") as f:
        return [line.strip() for line in f if line.strip()]


def print_sorted(title, scores):
    print(f"\n=== {title} ===")
    ordered = sorted(scores, key=scores.get, reverse=True)
    for name in ordered:
        print(f"  {name}: {round(scores[name], 2)}")
    return ordered


# --- Build the friendship graph from matrix.txt ---
rows = read_lines("matrix.txt")
names = rows[0].split(" | ")

graph = nx.Graph()
graph.add_nodes_from(names)

for i, row in enumerate(rows[1:]):
    person = names[i]
    values = row.split("|")[1].split()
    for j, val in enumerate(values):
        if val == "1":
            graph.add_edge(person, names[j])


# --- 3.1 Friends: person(s) with the most friends ---
friends_count = {}
for name in names:
    friends_count[name] = graph.degree(name)

max_friends = max(friends_count.values())
most_popular = [name for name in names if friends_count[name] == max_friends]
print("=== 3.1 Most friends ===")
print(" ", ", ".join(most_popular), f"({max_friends} friends)")


# --- 3.2 Sort all people by number of friends ---
print_sorted("3.2 Sorted by friends", friends_count)


# --- 3.3 Rating using shortest paths (Dijkstra) ---
# Distance d from a person contributes N / d points (e.g., 20 / 5 = 4 points)
num_people = len(names)
ratings = {}

for person, distances in nx.all_pairs_dijkstra_path_length(graph):
    total_points = 0.0
    for other, dist in distances.items():
        if dist > 0:
            total_points += num_people / dist
    ratings[person] = total_points

print_sorted("3.3 Rating", ratings)


# --- 3.4 Influential people (Rating * 0.5 * posting_rate) ---
posting_rates = {}
for line in read_lines("influence.txt"):
    name, rate = line.split(" : ")
    posting_rates[name] = float(rate)

influence_rating = {}
for name in names:
    influence_rating[name] = ratings[name] * 0.5 * posting_rates[name]

ordered_influence = print_sorted("3.4 Influence rating", influence_rating)
print("  Best person to contact:", ordered_influence[0])


# --- 3.5 Analyse book title against interests.txt ---
book_title = (
    "From T-Rex to Multi Universes: "
    "How the Internet has Changed Politics, Art and Cute Cats."
)
all_interests = read_lines("interests.txt")

book_topics = set()
for interest in all_interests:
    if interest.lower() in book_title.lower():
        book_topics.add(interest)

# Note: uncomment the next line if you also want to include "Books" since it is a book
# book_topics.add("Books")

print("\n=== 3.5 Book topics ===")
print(" ", ", ".join(sorted(book_topics)))


# --- 3.6 Promote it (Influence rating * 0.2 * matching interests) ---
people_interests = {}
for line in read_lines("people_interests.txt"):
    name, interests_str = line.split(" : ")
    people_interests[name] = set(interests_str.split())

promotion_score = {}
for name in names:
    matching = len(book_topics & people_interests[name])
    promotion_score[name] = influence_rating[name] * 0.2 * matching

ordered_promo = print_sorted("3.6 Book promotion score", promotion_score)
print("\nTop 5 people to contact:")
for name in ordered_promo[:5]:
    print(" ", name)

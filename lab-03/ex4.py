# Problem 4: Twitter Network & Sentiment Analysis (4.1 - 4.3)

import json
import os
import re
from collections import Counter

DATA_DIR = os.path.dirname(os.path.abspath(__file__))


# --- Load AFINN-111 emotion dictionary ---
afinn = {}
with open(os.path.join(DATA_DIR, "AFINN-111.txt"), "r", encoding="utf-8") as f:
    for line in f:
        line = line.strip()
        if line:
            word, score = line.split("\t")
            afinn[word] = int(score)


# --- Load tweets ---
with open(os.path.join(DATA_DIR, "tweets.json"), "r", encoding="utf-8") as f:
    tweets = json.load(f)


# --- 4.1 Count hashtags & 4.2 Compute emotional score for every tweet ---
hashtag_counts = Counter()
scored_tweets = []

scores_path = os.path.join(DATA_DIR, "scores.txt")
with open(scores_path, "w", encoding="utf-8") as out_file:
    for tweet in tweets:
        raw_text = tweet["text"]
        lower_text = raw_text.lower()

        # Remove URLs first so URL fragments are not mistaken for hashtags
        no_urls = re.sub(r"https?://\S+", " ", lower_text)

        # 4.1 Find hashtags
        for tag in re.findall(r"(?<!\w)#\w+", no_urls):
            hashtag_counts[tag] += 1

        # 4.2 Tokenize words (ignoring @mentions) and sum AFINN scores
        clean_text = re.sub(r"@\w+", " ", no_urls)
        words = re.findall(r"[a-z]+(?:'[a-z]+)?", clean_text)

        score = 0
        for word in words:
            if word in afinn:
                score += afinn[word]

        out_file.write(f"{tweet['id']} {score}\n")
        scored_tweets.append((score, raw_text.replace("\n", " ")))


# --- Print 4.1: Top 10 hashtags ---
print("=== 4.1 Top 10 Popular Hashtags ===")
for tag, count in hashtag_counts.most_common(10):
    print(f"  {tag}: {count}")


# --- Print 4.3: Top 10 positive & Top 10 negative tweets ---
scored_tweets.sort(key=lambda item: item[0])

print("\n=== 4.3 Top 10 Most Positive Tweets ===")
for score, text in reversed(scored_tweets[-10:]):
    print(f"  [{score:+d}] {text}")

print("\n=== 4.3 Top 10 Most Negative Tweets ===")
for score, text in scored_tweets[:10]:
    print(f"  [{score:+d}] {text}")

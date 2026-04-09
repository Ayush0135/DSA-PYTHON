from collections import Counter

word = ["apple", "banana", "orange", "apple", "grape", "banana", "apple", "grape", "grape", "banana", "orange", "apple"]
count = Counter(word)
print(count)
print(count.most_common(2)[0])
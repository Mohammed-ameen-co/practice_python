word1 = "eat"
word2 = "tea"

if sorted(word1) == sorted(word2):
    print("Anagram")
else:
    print("Not anagram")


# for words Grourp

words =  ["eat", "tea", "tan", "ate", "nat", "bat"]

groups = {}
for word in words:
    key = "".join(sorted(word))

    if key not in groups:
        groups[key] = []
    groups[key].append(word)
print(list(groups.values()))


# defaultdict(list) automatically creates an empty list when a new key is accessed. Therefore, we don't need to write if key not in groups 

from collections import defaultdict

words2 = ["eat", "tea", "tan", "ate", "nat", "bat"]

groups2 = defaultdict(list)

for word in words2:
    key = "".join(sorted(word))
    groups2[key].append(word)

print(list(groups2.values()))
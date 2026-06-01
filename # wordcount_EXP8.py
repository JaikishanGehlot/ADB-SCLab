# wordcount_user_input.py

# Take input from user
text = input("Enter a sentence: ")

# MAP phase
words = text.split()
mapped = [(word, 1) for word in words] 

# SHUFFLE & SORT phase
counts = {}
for word, count in mapped:
    if word in counts:
        counts[word] += count
    else:
        counts[word] = count

# REDUCE phase (output)
print("\nWord Count:")
for word in sorted(counts):
    print(f"{word}\t{counts[word]}")
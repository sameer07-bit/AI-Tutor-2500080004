word=input("Enter a word:") or "Python"

print("Word:",word)
print("Length of word:",len(word))

characters=list(word)

print("Characters in the given word:",characters)

pairs=list(zip(characters,characters[1:]))

print("adjacent pairs:",pairs)

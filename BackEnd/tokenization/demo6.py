# word level tokenization
text=input("Enter a sentence:") or "I love learning python"
print("text:",text)
tokens=text.split()
print("tokens:",tokens)
print("Length of tokens:",len(tokens))

stoi = {}
itos = {}

with open("data/shakespeare.txt", "r", encoding="utf-8") as file:
    text = file.read()

print(text[:500])

with open("data/shakespeare.txt", "rb") as file:
    binarytext = file.read()

print(binarytext[:500])

print("\nCorpus length: ", len(text))
print("\nCorpus length Binary: ", len(binarytext))

print("------------------------------------------------------------------")

vocabulary = sorted(set(text))

print(vocabulary)
print("\nVocabulary size:", len(vocabulary))

print("------------------------------------------------------------------")


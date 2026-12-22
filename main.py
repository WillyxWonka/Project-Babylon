from src.tokenizer import build_vocabulary, encode, decode,create_training_pairs 

with open("data/shakespeare.txt", "r", encoding="utf-8") as file:
    text = file.read()
    

stoi, itos = build_vocabulary(text)

# encoded = encode(text, stoi)
# decoded = decode(encoded, itos)
#
# assert text == decoded

sample = encode("hello", stoi)

inputs, targets = create_training_pairs(text)


print("------------------------------------------------------------------")
# print("Tokenizer test passed!")
# print("Total tokens:", len(encoded))
# print("First 20 tokens:", encoded[:20])


print("Inputs:", inputs)
print("Targets:", targets)

print("------------------------------------------------------------------")


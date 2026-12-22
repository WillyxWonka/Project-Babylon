from src.tokenizer import build_vocabulary, encode, decode,create_training_pairs 
from src.dataset import split_dataset

with open("data/shakespeare.txt", "r", encoding="utf-8") as file:
    text = file.read()
    

stoi, itos = build_vocabulary(text)

encoded = encode(text, stoi)
# decoded = decode(encoded, itos)
# assert text == decoded
#sample = encode("hello", stoi)

#inputs, targets = create_training_pairs(text)

train, validation = split_dataset(encoded)

train_inputs, train_targets = create_training_pairs(train)

val_inputs, val_targets = create_training_pairs(validation)

print("------------------------------------------------------------------")
# print("Tokenizer test passed!")
print("Total tokens:", len(encoded))
print("Training Tokens:", len(train) )
print("Validation Tokens: ", len(validation))
# print("First 20 tokens:", encoded[:20])

print()

#print("Inputs:", inputs)
#print("Targets:", targets)

print("------------------------------------------------------------------")


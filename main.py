from src.tokenizer import build_vocabulary, encode, decode,create_training_pairs 
from src.dataset import split_dataset
from src.bigram import initialize_counts, train_bigram, get_probabilities

# turn dataset into a variable "text" 
with open("data/shakespeare.txt", "r", encoding="utf-8") as file:
    text = file.read()
    

#build str -> int and int -> str dictionaries of the dataset
stoi, itos = build_vocabulary(text)

#----ENCODE AND DECODE TEST-------
encoded = encode(text, stoi)
# decoded = decode(encoded, itos)
# assert text == decoded
#sample = encode("hello", stoi)
#inputs, targets = create_training_pairs(text)

#print("Inputs:", inputs)
#print("Targets:", targets)

#-----------------------------------

#----TOKENIZE DATASET TEST---------
train, validation = split_dataset(encoded)

train_inputs, train_targets = create_training_pairs(train)

val_inputs, val_targets = create_training_pairs(validation)

print("Tokenizer-------------------")
print("Total tokens:", len(encoded))
print("Training Tokens:", len(train) )
print("Validation Tokens: ", len(validation))
print("Tokenizer END---------------\n")
#-----------------------------------

#----BIGRAM TEST--------------------
counts = initialize_counts(len(stoi))

#initialize bigram matrix for pair counts 
print("Bigram-------------------")
print("Rows:", len(counts))
print("Columns:", len(counts[0]))

#populate bigram count matrix with training data 
train_bigram(counts, train_inputs, train_targets)
print("Training complete!")


#verify bigram counts/transitions have been recorded
total_counts = 0

for row in counts:
    total_counts += sum(row)

print("Total learned transitions:", total_counts)
assert total_counts == len(train_inputs)

print("Bigram END----------------\n")

assert len(counts) == len(stoi)
assert len(counts[0]) == len(stoi)
#------------------------------------

#----PROBOBILITIES TEST--------------
current_token = stoi["q"]

probabilities = get_probabilities(counts, current_token)

print("Probabilites----------------\n")

for index, probability in enumerate(probabilities):

    if probability > 0:
        print("key: " + itos[index] + " Probability: ", probability)

print("Probabilities END----------------\n")
#------------------------------------


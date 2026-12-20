from src.tokenizer import build_vocabulary, encode, decode 

with open("data/shakespeare.txt", "r", encoding="utf-8") as file:
    text = file.read()
    

stoi, itos = build_vocabulary(text)

list = encode(["h","e","l","l","o"], stoi)
word = decode(list, itos) 

print("------------------------------------------------------------------")

#print("String to int: ", stoi)
#print("--- --- --- ---")
#print("Int to string: ", itos)
print("encoded: " ,list)
print("decoded: " ,word)
print("------------------------------------------------------------------")


from src.tokenizer import build_vocabulary 

with open("data/shakespeare.txt", "r", encoding="utf-8") as file:
    text = file.read()
    

stoi, itos = build_vocabulary(text)

  
print("------------------------------------------------------------------")

print("String to int: ", stoi)
print("--- --- --- ---")
print("Int to string: ", itos)

print("------------------------------------------------------------------")


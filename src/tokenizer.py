
def build_vocabulary(text: str):
    
    #with type hints and one without
    stoi: dict[character, int] = {}
    itos = {}

    vocabulary = sorted(set(text))

    for index,character in enumerate(vocabulary):
        stoi[character] = index
        itos[index]=character
    
    return stoi, itos
   



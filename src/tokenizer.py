
def build_vocabulary(text: str):
    
    #with type hints and one without
    stoi: dict[character, int] = {}
    itos = {}

    vocabulary = sorted(set(text))

    for index,character in enumerate(vocabulary):
        stoi[character] = index
        itos[index]=character
    
    return stoi, itos

def encode(text: str, stoi: dict[str,int]) -> list[int]:
    answer = []

    for character in text:
        answer.append(stoi[character])

    return answer
   

def decode(tokens: list[int], itos: dict[str,int]) -> str:
    answer: list[character] = []

    for int in tokens:
        answer.append(itos[int])

    return "".join(answer)
   


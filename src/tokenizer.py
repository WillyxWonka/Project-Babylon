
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
   

def decode(tokens: list[int], itos: dict[int, str]) -> str:
    answer: list[str] = []

    for token in tokens:
        answer.append(itos[token])

    return "".join(answer)

# creates the pair of current token and the next token that follows it
# these are the raw tokens also nothing is probabilit-ized or counted here 
# just a list of inputs and a "1-shifted list" of the target outputs 
def create_training_pairs(tokens: list[int]) -> tuple[list[int], list[int]]:
    """
        Splits a sequence of token IDs into aligned (input, target) pairs 
        for next-token prediction.

        Note: Operates strictly on raw integer token IDs before embeddings, 
        logits, or probabilities are computed.
    """

    inputs: list[int] = []
    targets: list[int] = []
    
    #"starting at 0 up to the end -1 "
    inputs = tokens[:-1]
    #"starting at 1(not zroe) going to the end"
    targets = tokens[1:]

    return inputs, targets

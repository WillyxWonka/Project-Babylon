import random 

def initialize_counts(vocab_size: int) -> list[list[int]]:

    # Construct a vocab_size x vocab_size matrix of zeros
    matrix: list[list[int]] = []

    for i in range(vocab_size):
        row:list[int] = []
        for j in range(vocab_size):
            row.append(0) 
        
        matrix.append(row)
    
    return matrix

def train_bigram(counts: list[list[int]], inputs: list[int],targets: list[int]) -> None:
    
    for current_token, next_token in zip(inputs, targets):
        counts[current_token][next_token] += 1

#"laplace smoothing"" is added to get better probabilities and prevent 0.0 probabilities
def get_probabilities( counts: list[list[int]], current_token: int, alpha: float = 0.0 ) -> list[float]:
    
    probabilities: list[float] = []
    
    row: list[int] = counts[current_token]
    row_sum = sum(row)
    vocab_size = len(row)

    if row_sum == 0 and alpha == 0.0:
        for count in row:
            probabilities.append(1.0 / vocab_size)

        return probabilities

    denominator = row_sum + (alpha * vocab_size)
    for prob in row:
        probabilities.append((prob + alpha)/denominator)
        
    return probabilities


#predict next token based random value using python.random from the tokens row in the counts matrix
def predict_next_token( counts: list[list[int]], current_token: int) -> int:
    
    #this represents the keys used for the rows of the counts matrix of 0-64 or whatever length is
    possible_tokens = list(range(len(counts)))

    #gets  the probablity row/options of the current_token from the counts matrix
    probabilities: list[float] = get_probabilities(counts, current_token, 1.0)
    
    #random.choices returns an array not the singular value youd think, even if it only returns a single value or the "k" parameter
    selectedResponse = random.choices( possible_tokens, weights=probabilities, k=1 )
    selected = selectedResponse[0]
    
    return selected

def generate(counts: list[list[int]], start_token: int, num_tokens: int)->list[int]:
    tokenResponseKeys: list[int] = []
    current_token = start_token
    tokenResponseKeys.append(current_token)

    for i in range(num_tokens):
        current_token = predict_next_token(counts, current_token)
        tokenResponseKeys.append(current_token)
    
    return tokenResponseKeys

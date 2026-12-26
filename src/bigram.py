def initialize_counts(vocab_size: int) -> list[list[int]]:

    # Construct a vocab_size x vocab_size matrix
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


def get_probabilities( counts: list[list[int]], current_token: int ) -> list[float]:
    
    probabilities: list[float] = []
    
    row: list[int] = counts[current_token]
    row_sum = sum(row)

    if row_sum == 0:
        for count in row:
            probabilities.append(1.0 / len(row))

        return probabilities


    for prob in counts[current_token]:
        probabilities.append(prob/row_sum)
        
    return probabilities


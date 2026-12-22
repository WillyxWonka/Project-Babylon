def initialize_counts(vocab_size: int) -> list[list[int]]:

    # Construct a vocab_size x vocab_size matrix
    matrix: list[list[int]] = []

    for i in range(vocab_size):
        row:list[int] = []
        for j in range(vocab_size):
            row.append(0) 
        
        matrix.append(row)
    
    return matrix 

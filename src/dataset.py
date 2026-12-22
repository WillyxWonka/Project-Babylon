

def split_dataset(tokens: list[int], train_ratio: float = 0.9)-> tuple[list[int], list[int]]:
    
    splitVal = int(len(tokens) * train_ratio)
    train: list[int] = tokens[:splitVal] 
    validation: list[int] = tokens[splitVal:]
    
    return train, validation

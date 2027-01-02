import math

from src.bigram import get_probabilities

def evaluate_bigram( counts: list[list[int]], inputs: list[int], targets: list[int]) -> float:
    
    total_loss: float = 0.0
    num_pairs: int = len(targets)

    for index, current_token in enumerate(inputs):
        #get the current tokens list of smoothed next token probabiliites
        probabilities = get_probabilities(counts, current_token, 1.0)
        
        #now get the probability assigned to the actual next token from the return 
        #probabilities of the current token and do the nifty math stuffs
        
        targetNext = targets[index] #token-ID from targets that came next at the point in the data
        targetNextProb = probabilities[targetNext]
        
        total_loss += -math.log(targetNextProb)

    return total_loss/num_pairs

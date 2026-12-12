import numpy as np

def random_predict(number:int=1) -> int:
    """Randomly guess the number

    Args:
        number (int, optional): A chosen number. Defaults to 1.

    Returns:
        int: Number of tries
    """

    count = 0

    while True:
        count += 1
        predict_number = np.random.randint(1, 101) # assumed number
        if number == predict_number:
            break # we exit the code, if we guessed correctly
    return(count)
print(f'Number of guesses: {random_predict()}')

def score_game(random_predict) -> int:
    """How many tries it takes on average out of 1000 ways, our algorith guesses correctly

    Args:
        random_predict ([type]): function of guessing

    Returns:
        int: average number of tries
    """

    count_ls = [] #list for saving number of tries
    np.random.seed(1) # we fix the seed for reproducibility
    random_array = np.random.randint(1, 101, size=(1000)) # we chose number of numbers 

    for number in random_array:
        count_ls.append(random_predict(number))

    score = int(np.mean(count_ls)) # we calculate average number of tries

    print(f'The number tries, on average, that it takes for your algorithm to guess the number is {score}')  
    return(score)

# RUN
if __name__ == '__main__':
    score_game(random_predict)

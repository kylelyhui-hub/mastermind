import random

def generate_code():
    random_code = ""
    for _ in range(4):
        random_code += chr(random.randrange(65, 71))
    return random_code

def count_exact_and_inexact_matches(secret_code, guessed_code):
    exact_matches = 0
    inexact_matches = 0

    secret_list = list(secret_code)
    guess_list = list(guessed_code)

    for i in range(4):
        if guess_list[i] == secret_list[i]:
            exact_matches += 1
            secret_list[i] = None
            guess_list[i] = None

    for i in range(4):
        if guess_list[i] is not None and guess_list[i] in secret_list:
            inexact_matches += 1
            secret_list[secret_list.index(guess_list[i])] = None

    return (exact_matches, inexact_matches)

# Main game starts here...
secret_code = generate_code()
print("DEBUG MESSAGE: secret_code=", secret_code)

tries = 0

while True:
    tries += 1
    print("Attempt number:", tries)
    guess = input("What is your guess? ")

    if len(guess) == 4:
        exact_matches, inexact_matches = count_exact_and_inexact_matches(secret_code, guess)
        feedback = "Num correct exactly: " + str(exact_matches) + ".  Num correct inexactly: " + str(inexact_matches)
        print("Feedback:", feedback)

        if exact_matches == 4:
            print("Congratulations. That took", tries, "tries.")
            break
    else:
        print("Please enter a string of length 4.")

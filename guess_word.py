secret = "python"
guess = ''
guess_count = 0
guess_limit = 5
out_of_guess = False

while guess != secret and not out_of_guess:

    if guess_count < guess_limit:
        guess = input("enter your guess: ")
        guess = guess.lower()
        if guess.isdigit():
            print("please enter word not number")
            continue
    else:
        out_of_guess = True
    guess_count += 1
    print("left chance: ", guess_limit - guess_count)
if out_of_guess == True:
    print("you lose!")
else:
    print("you win!")




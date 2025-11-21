import random
words3=['cup','rug','bat','run','ill','hen']
words4=['band','call','game','four','word','rice']
words5=['magic','alert','beach','music','leave','apple']
while True:
    guessed_letters=[]
    tries= 6

    print('WELCOME TO MY HANGMAN GAME\n')
    print('HOPE YOU BROUGHT YOUR BEST')
    print()
    print('can you guess the word')
    print()
    while True:
        length_of_words= input('what length of words do you want to start with 3/4/5: ')
        if length_of_words=='3':
            words= random.choice(words3)
            print('_'*len(words))
            break
        elif length_of_words== '4':
            words= random.choice(words4)
            print('_'*len(words))
            break
        elif length_of_words== '5':
            words= random.choice(words5)
            print('_'*len(words))
            break
        else:
            print('pick either 3,4 or 5 letter word')

    while tries> 0:
        print()
        guess= input('guess a letter: ' )

        if len(guess) != 1:
            print()
            print('enter a single letter!!')
        elif not guess.isalpha():
            print()
            print('enter an alphabet!')
        elif guess in guessed_letters:
            print()
            print('you have guessed that already')
            continue
        else:
            guessed_letters.append(guess)

        if guess in words:
            print('correct')
        else:
            tries -= 1
            print(f'you have {tries} tries left')
        mystery=''
        for ch in words:
            if ch in guessed_letters:
                mystery += ch +''
            else:
                mystery += '_'

        print('Word:', ' '.join(mystery))
            
        if '_'not in mystery:
            print (f' you win !!! the word was {words}')
            break

        if tries == 0:
            print(f'you lost!! the word is {words}')

    play_again = input('\nDo you want to play again? (y/n): ').lower()
    if play_again != 'y':
        print('Thanks for playing! Goodbye 👋')
        break

        






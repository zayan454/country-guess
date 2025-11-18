import random
country_list=['UNITED STATES', 'CHINA', 'INDIA', 'RUSSIA', 'UNITED KINGDOM', 'FRANCE', 'GERMANY', 'JAPAN', 'CANADA', 'BRAZIL', 'ITALY', 'AUSTRALIA', 'SOUTH KOREA', 'MEXICO', 'INDONESIA', 'SAUDI ARABIA', 'TURKEY', 'NETHERLANDS', 'SWITZERLAND', 'SWEDEN', 'ARGENTINA', 'BELGIUM', 'POLAND', 'NORWAY', 'THAILAND', 'EGYPT']
country=random.choice(country_list)
attempts=10
guessed_countries=['_']*len(country)
while attempts > 0:
  print('\nCurrent word: ' + ' '.join(guessed_countries))

  guess = input('Guess a letter: ').upper()

  if guess in country:
    for i in range(len(country)):
        if  country[i] == guess:
            guessed_countries[i] = guess
    print('Great guess!')
  else:
    attempts -= 1
    print('Wrong guess! Attempts left: ' + str(attempts))
  if '_' not in guessed_countries:
    print('\nCongratulations!! You guessed the word: ' + country)
    break

if attempts == 0 and '_' in guessed_countries:
  print('\nYou\'ve run out of attempts! The word was: ' + country)
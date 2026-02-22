# Setup

import datetime
import json
countries = []
country_codes = []
vcountries = []
vcountry_codes = []

# read the json files to extract the data
def setupcountries():
    global countries, country_codes, vcountries, vcountry_codes
    with open('countries.json', 'r') as file:
        data = json.load(file)
    countries = [country['name'].upper() for country in data]
    country_codes = [code['code'].upper() for code in data]

    with open('visa_countries.json', 'r') as file:
        vdata = json.load(file)
    vcountries = [vcountry['name'].upper() for vcountry in vdata]
    vcountry_codes = [vcode['code'].upper() for vcode in vdata]

# function for input which only accepts integers
def intinput(question, lower, upper):
    while True:
        raw = input(f'\n{question}\n')
        try:
             value = int(raw)
        except ValueError:
             print(f'Invalid answer. The answer must be an integer and between {lower} and {upper} (inclusive).')
             continue
        if lower <= value <= upper:
             return value
        else:
             print(f'Invalid answer. The answer must be an integer and between {lower} and {upper} (inclusive).')

# function which only accepts y/n, returns true or false
def affirm(question):
    while True:
        answer = input(f'\n{question}\n')
        if answer.lower() == 'yes' or answer.lower() == 'y':
            return True
        elif answer.lower() == 'no' or answer.lower() == 'n':
            return False
        else:
            print(f'Invalid answer. The answer must be either YES/Y or NO/N.')
            continue

# function which lists options; n is the number of options
def options(question, n, *options):
    # Ensure the number of options given is equal to n
    if not isinstance(n, int) or n <=0 or n >= 100:
        raise ValueError('n must be a positive integer less than 100')
    if len(options) != n:
        raise ValueError(f'Expected {n} options, but got {len(options)}')
    # Print the question
    print(question)
    # Set the format to [01] option 1, [02] option 2 etc
    chunks = []
    for i, label in enumerate(options, start=1): # Sets the numbers to start from 1
        # formatting
        idx = f'[{i:02d}]'
        chunks.append(f'{idx} {label}')
    for chunk in chunks:
        print(chunk)

# function which accepts only integers and requires confirmation
def intconfirm(question, confirm, lower, upper):
    valid = False
    while valid == False:
        output = intinput(question, lower, upper)
        valid = affirm(confirm)
    return output

# age function, returns a datetime
def age():
    from datetime import datetime
    while True:
        raw = input('Input your date of birth below (DD MM YYYY):\n').strip()
        try:
            date_obj = datetime.strptime(raw, '%d %m %Y')
            return date_obj
        except:
            print('Invalid input.')
            continue

# gets years from age function
def years():
    dob = age()
    years = (datetime.datetime.now().year - dob.year)
    if (datetime.datetime.now().month, datetime.datetime.now().day) < (dob.month, dob.day):
        years -= 1
    return years

# citizenship
def citizenship():
    while True:    
        c = input('What country do you have citizenship from? Enter a country name or two-letter country code.\nn.b. for British visitors, please use the code GB as opposed to UK.\n\n').upper()
        if c in countries or c in country_codes:
            if affirm(f'Do you have citizenship from {c}?') == True:
                if c in vcountries or c in vcountry_codes:
                    print('To enter St. Vincent and the Grenadines, you must have a visa. Please speak to the officer on duty if you already have one.')
                    return True
                else:
                    print('You are permitted entry into St. Vincent and the Grenadines.')
                    return False
        else:
            print('Invalid input. You must enter a country name or a two-letter country code. \n \n')
            continue

# setup function
def setup():
    print('-' * 60)
    print(' Petit Nevis | St Vincent and the Grenadines Border Control')
    print('-' * 60)
    t = datetime.datetime.now()
    hhmmss = t.strftime('%X %p')
    ddmmyyyy = t.strftime('%a %d %b %Y')
    print(f'{hhmmss} | {ddmmyyyy}')
    print ('\n')
    

# Setup
setupcountries()
setup()
score = 40
score_multiplier = 1
name = ''
print('Before entering Petit Nevis, you will need to answer a few questions. You will need to pay an entry fee.')
print('Please ensure a border control officer is supervising this process.')

# Runcode
valid = False
while valid == False:
    name = input('What is your full name? \n')
    valid = affirm(f'Is your full name {name}? \n')

while True:
    age_ = years()
    if affirm(f'You are {age_} years old. Is this correct?') == True:
        break
if age_ < 12:
    score_multiplier -= 0.1
elif age_ < 18:
    score_multiplier -= 0.05
elif age_ > 60:
    score_multiplier -= 0.03

country = citizenship()
if country == True:
    score += 200 # The visa fee is 200 XCD for countries which require a visa

length = intconfirm('How long is your stay in days?', 'Please confirm below:', 1, 365)
score += 10*(length-1)
if length == 1:
    score_multiplier += 0.25
elif length < 5:
    score_multiplier += 0.05

options('Where are you staying?', 3, 'Campsite/Eco-Lodge', 'Hotel/Guesthouse/Villa', 'Cruise ship')
location = intinput('Pick one of the options:', 1, 3)
if location == 1:
    score_multiplier -= 0.1
elif location == 3:
    score_multiplier += 0.3

options('What is your reason for travel?', 4, 'Business', 'Leisure', 'Treasure Hunting', 'Cruise Tourism')
reason = intinput('Pick one of the options:', 1, 4)
score_multiplier += 0.05*(reason-1)

options('What mode of travel did you take from your original location?', 5, 'Public Transportation (inc. buses, coaches)', 'Cars and other motor vehicles (inc. motorcycles)', 'Sailboat/Small Boats', 'Cruise ship', 'Aircraft')
mode = intinput('Pick one of the options:', 1, 5)
if mode == 1 or mode ==3:
    score_multiplier -= 0.1
if mode == 2:
    score_multiplier += 0.1
if mode == 4 or mode == 5:
    score_multiplier += 0.2

options('Which best describes your medical condition at present?', 4, 'Healthy', 'Non-contagious disease', 'Contagious disease', 'Non-contagious and contagious disease')
health = intinput('Pick one of the options:', 1, 4)
if health == 3 or health == 4:
    score_multiplier += 0.25

options('Which best describes your medical condition in the last six months?', 4, 'Healthy', 'Non-contagious disease', 'Contagious disease', 'Non-contagious and contagious disease')
health = intinput('Pick one of the options:', 1, 4)
if health == 3 or health == 4:
    score_multiplier += 0.05

criminal = affirm('Do you have a criminal record of any kind in the last 365 days in your home country?')
if criminal == True:
    score_multiplier += 0.1

score = score*score_multiplier

print(f'Based on your current position, you will be required to pay {score:.2f} XCD to enter Petit Nevis.')
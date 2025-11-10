def studentname(myName, myEmail, myBBUsername):
    myName = "Saritha Manickam"
    myEmail = "sarimani302@gmail.com"
    myBBUsername = "965xvipa"
    return myName, myEmail, myBBUsername


def calAverage(numbers):
    if not numbers:
        return 0.0
    result = sum(numbers) / len(numbers)
    return round(result, 2)


def countCharacter(sentence):
    total_letters = 0
    total_uppercase = 0
    total_lowercase = 0
    total_digits = 0
    total_other = 0

    for char in sentence:
        if char.isalpha():
            total_letters += 1
            if char.isupper():
                total_uppercase += 1
            else:
                total_lowercase += 1
        elif char.isdigit():
            total_digits += 1
        else:
            total_other += 1

    return [total_letters, total_uppercase, total_lowercase, total_digits, total_other]


def excludeItem(item1, item2):
    set1 = set(item1)
    set2 = set(item2)
    result = list(set1.intersection(set2))
    return result



def secondLarge(numbers):
    if any(not isinstance(num, int) for num in numbers):
        return -999
    unique_numbers = list(set(numbers))
    if len(unique_numbers) == 0:
        return None
    elif len(unique_numbers) == 1:
        return unique_numbers[0]
    elif len(unique_numbers) == 2:
        return min(unique_numbers)
    unique_numbers.sort()
    return unique_numbers[-2]


def isValidPassword(password):
    if len(password) < 10:
        return False

    has_upper = False
    has_lower = False
    digit_count = 0
    special_count = 0

    for c in password:
        if c.isupper():
            has_upper = True
        elif c.islower():
            has_lower = True
        elif c.isdigit():
            digit_count += 1
        else:
            special_count += 1

    return (has_upper and has_lower and
            digit_count >= 3 and special_count >= 2)


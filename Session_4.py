"""
# Python Basics II Exercises
**Strings**:
   1. Write a function to count the number of vowels in a given string.
   2. Write a function that takes a string and returns the same string but with every second letter capitalized.

**List**:
   3. Write a function that takes a list of numbers and returns a new list containing only the even numbers.
   4. Write a function that takes a list and returns a new list with duplicate values removed.

**P.S. ALL CODE MUST BE CLEAN, READABLE, WELL EXPLAINED, AND FOLLOWS THE PEP 8 STYLE GUIDE.**

Happy coding!!
"""

def countvowels(text:str)-> int:
    """**This function returns the number of vowels in a string when it takes** like : string {Ahmad}  return: 2 """
    count = 0
    vowelsLetters = ["I","i","e","E","o","O","a","A","u","U"]
    for t in text:
        for letter in vowelsLetters:
            if letter == t:
                count+=1
    return count

"""**This function returns the same string but with every second letter capitalized** like : string {mohmmad is a student}  return: mOhmmad iS a sTudent"""

def capital_scond_letters(text:str)->str:
    re=[]
    result=""
    for word in text.split():
        if len(word)>1:
            word = word[0] + word[1].upper() + word[2:]
        re.append(word)
    for i in re:
        result = result + i+" "
    return result


def return_even_number(numbers:list)->list:
    """This function returns a new list containing only the even numbers** like : list =[2,3,4]  return: [2,4]"""

    return [ i for i in numbers if i%2==0]


def remov_duplicate(items:list,order:bool = False)->list:
    """This function returns a new list with duplicate values removed** like : list =[2,3,4,2]  return: [2,3,4]"""
    if order:    
        unq_items=[]
        for item in items:
            if item not in unq_items:
                unq_items.append(item)
        return unq_items
    else:
        return list(set(items))


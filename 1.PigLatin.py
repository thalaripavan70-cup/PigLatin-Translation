"""Pig Latin , by AI Sweigart al@inventwithpython.com
Translate English messeges into Igpay Atinlay.
View this code at http://nostrach.com/big-book-small-python-projects
Tags: short,word"""

try:
    import pyperclip
except ImportError:
    print('pyperclip Not Downloaded')

VOWELS = ('a' ,'e' , 'i' , 'o' , 'u' , 'y')

def main():
    print(''' Igpay Atinlay (Pig Latin)
By AI Sweigart al@inventwithpython.com

Enter your messege:''')
    pigLatin = englishToPigLatin(input('> '))

    print(pigLatin)

    try:
        pyperclip.copy(pigLatin)
        print('(Copird pig latin to clipboard.)')
    except NameError:
        pass

def englishToPigLatin(messege):
    pigLatin = ''
    for word in messege.split():
        prefixNonLetters = ''
        while len(word) > 0 and not word[0].isalpha():
            prefixNonLetters += word[0]
            word = word[1:]
        if len(word)==0:
            pigLatin = pigLatin + prefixNonLetters + ' '
            continue

        suffixNonLetters = ''
        while not word[-1].isalpha():
            suffixNonLetters = word[-1] + suffixNonLetters
            word = word[:-1]

        wasUpper = word.isupper()
        wasTitle = word.istitle()

        word = word.lower()

        prefixConsonents = ''
        while len(word) > 0 and not word[0] in VOWELS:
            prefixConsonents +=  word[0]
            word = word[1:]

        if prefixConsonents != '':
            word += prefixConsonents + 'vada'
        else:
            word += 'pav'

        if wasUpper:
            word = word.upper()
        if wasTitle:
            word = word.title()


        pigLatin += prefixNonLetters + word + suffixNonLetters + ' '
    return pigLatin

if __name__ == '__main__':
    main()


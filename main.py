# This converts text to morse code and vice versa, morse code signs to text.
# simple CLI which prints to terminal.

# TODO: Create a dictionary with Alphabet and Morse code


CODE = {'A': '.-', 'B': '-...', 'C': '-.-.',
        'D': '-..', 'E': '.', 'F': '..-.',
        'G': '--.', 'H': '....', 'I': '..',
        'J': '.---', 'K': '-.-', 'L': '.-..',
        'M': '--', 'N': '-.', 'O': '---',
        'P': '.--.', 'Q': '--.-', 'R': '.-.',
        'S': '...', 'T': '-', 'U': '..-',
        'V': '...-', 'W': '.--', 'X': '-..-',
        'Y': '-.--', 'Z': '--..',

        '0': '-----', '1': '.----', '2': '..---',
        '3': '...--', '4': '....-', '5': '.....',
        '6': '-....', '7': '--...', '8': '---..',
        '9': '----.'
        }

# Reverse morse code alphabet to be able to translate from morse to alphbet.
CODE_REV = {value: key for (key, value) in CODE.items()}
TEXT = []

translate = True
direction = input("What would you like to translate? Enter 'MA' for Morse to Alphabet or 'AM' for Alphabet to Morse! : ").upper()
while translate:
    if direction == 'AM':
        text = input("Write the Text you want to translate to morse code: ")

        if text == 'exit':  #adds possibility to end translation
            translate = False
        else:
            text_to_morse = text.replace(" ", "").upper()
            print(text_to_morse)

            morse_code = []
            for i in text_to_morse:
                if i not in CODE:
                    print(f"'{i}' is not a letter or number try again")
                    output = ''
                else:
                    morse_code.append(CODE[i])
                    output = '|'.join(morse_code)
                    print(output)

            if text == "exit": #adds possibility to end translation
                should_translate = False

    if direction == 'MA':
        morse = input("Type MORSE CODE you want to translate sign by sign: ")
        if morse == 'exit':
            translate = False

        elif morse not in CODE_REV:
            print(f"This sign {morse} is no MORSE Code: Try Again")
        else:
            TEXT.append(CODE_REV[morse])
            print(TEXT)




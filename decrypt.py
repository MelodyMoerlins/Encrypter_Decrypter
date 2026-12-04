def decrypt(text,shift,reorder):
    reordered = freorder(text,reorder)
    shifted = fshift(reordered,shift)
    return shifted

def fshift(text,shift):
    result = ''
    for char in text:
        num = ord(char) - shift
        while num < ord(' '):
            num = num + 95
        result = result + chr(num)
    return result

def freorder(text, reorder):
    result = ''
    x = 0
    while reorder > 0:
        for digit in text:
            if x > 0:
                result = result + digit
            x = x + 1
        result = result + text[0]
        text = result
        result = ''
        x = 0
        reorder = reorder - 1
    
    return text
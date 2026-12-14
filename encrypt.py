def encrypt(text, shift, reorder):
    shifted = fshift(text,shift)
    reordered = freorder(shifted,reorder)
    return reordered

def fshift(text,shift):
    result = ""
    for letter in text:
        start = int(ord(letter))
        new = start + shift

        # while new > ord('~'):
        #     new = new - ord('~') - 2
        
        new = ((new - 32) % 95) + 32

        newchar = chr(new)
        result = result + newchar
    return result

def freorder(text,reorder):
    while reorder > 0:
        x = 0
        result = ''
        for digit in text:
            if x < len(text) - 1 :
                result = result + digit
            x = x + 1
        result = text[-1] + result
        text = result
        reorder = reorder - 1
    result = text
    return result

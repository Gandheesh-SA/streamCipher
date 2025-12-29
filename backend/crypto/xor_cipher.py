
def xor(text,keystream):
    result = []

    for i in range(len(text)):
        result.append(chr(ord(text[i]) ^ ord(keystream[i])))

    return ''.join(result)
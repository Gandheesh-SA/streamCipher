def repeating_key_keystream(key, length):
   
    keystream = (key * (length // len(key) + 1))[:length]
    return keystream

def generated_keystream(key, length):
    seed = sum(ord(c) for c in key)
    import random
    random.seed(seed)
    return "".join(chr(random.randint(0,255)) for _ in range(length))

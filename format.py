def clear(): # очищення формату
    print("\033[0m", end='')
    
def bold(text): # жирним
    return f"\033[1m{text}\033[0m"

def underline(text): # підкреслення
    return f"\033[4m{text}\033[0m"

def blinking(text): # миготіння 
    return f"\033[5m{text}\033[0m"

def strikethrough(text): # закреслення
    return f"\033[9m{text}\033[0m"


def color(text, r, g, b): # колір тексту
    r = min(5, max(0, r))
    g = min(5, max(0, g))
    b = min(5, max(0, b))
    index = 16 + 36*r + 6*g + b

    return f"\033[38;5;{index}m{text}\033[0m"

def bg_color(text, r, g, b): # колір фону
    r = min(5, max(0, r))
    g = min(5, max(0, g))
    b = min(5, max(0, b))
    index = 16 + 36*r + 6*g + b

    return f"\033[48;5;{index}m{text}\033[0m"
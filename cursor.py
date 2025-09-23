def move(line, column): # переміщення на рядок і колонку курсора
    print(f"\033[{line+1};{column+1}H", end='')


def up(n=1): # вгону на n
    print(f"\033[{n}A", end='')
    L+n

def down(n=1): # вниз на n
    global L, C
    print(f"\033[{n}B", end='')
    L-n

def right(n=1): # вправо на n
    global L, C
    print(f"\033[{n}C", end='')
    C+n

def left(n=1): # вліво на n
    global L, C
    print(f"\033[{n}D", end='')
    C-n


def init(): # ініціалізація курсора(синхронізація з запам'ятованою позицією)
    move(0, 0)
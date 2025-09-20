def move(line, column): # переміщення на рядок і колонку курсора
    global L, C
    print(f"\033[{line+1};{column+1}H", end='')
    L = line
    C = column


def up(n=1): # вгону на n
    global L, C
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

L = 0 # рядок курсора
C = 0 # колонка курсора

def init(): # ініціалізація курсора(синхронізація з запам'ятованою позицією)
    global L, C
    move(L, C)
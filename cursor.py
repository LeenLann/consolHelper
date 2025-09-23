def move(line, column): # переміщення на рядок і колонку курсора
    print(f"\033[{line+1};{column+1}H", end='')


def up(n=1): # вгону на n
    print(f"\033[{n}A", end='')

def down(n=1): # вниз на n
    print(f"\033[{n}B", end='')

def right(n=1): # вправо на n
    print(f"\033[{n}C", end='')

def left(n=1): # вліво на n
    print(f"\033[{n}D", end='')


def init(): # ініціалізація курсора(синхронізація з запам'ятованою позицією)
    move(0, 0)
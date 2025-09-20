import format
import cursor
import os



def clear(): # очистка екрану
    print("\033[2J")

def get_terminal_size(): # отримання розміру терміналу
    terminal_size = os.get_terminal_size()
    return terminal_size.lines, terminal_size.columns

class Screen:
    zeroChar = "\0" # нульовий символ для пропуску відмальовування символів
    def __init__(self):
        self.t_lines, self.t_columns = get_terminal_size()
        os.system("cls" if os.name == "nt" else "clear")
        print(" "*self.t_lines*self.t_columns)
        cursor.init()
    
    def pasteRectangle(self, linesList: list[str], line, column): # вставка списку рядків як "прямокутник"
        for i, s_line in enumerate(linesList):
            for j, ch in enumerate(s_line):
                if not (0<=line+i<self.t_lines) or not (0<=column+j<self.t_columns) or ch == self.zeroChar: continue # пропуск відмальовування в разі нульового символу або виходу за межі терміналу
                cursor.move(line+i, column+j)
                print(ch, end='')

    def updateSize(self): # використовується для оновлення розміру екрану, при цьому стираючи все що було надруковано
        self.t_lines, self.t_columns = get_terminal_size()
        os.system("cls" if os.name == "nt" else "clear")
        print(" "*self.t_lines*self.t_columns)
        cursor.init()


def init():
    return Screen()



if __name__ == "__main__": # тестовий код
    def hexaNum(n):
        hexagone = ["\0\0_______\0\0\0",
                    "\0/o\0\0\0\0\0o\\",
                    f"/o\0\0\0{n}\0\0\0o\\",
                    "\\o\0\0\0\0\0\0\0o/",
                    "\0\_______/",
                    ]
        if n > 9:
            hexagone = ["\0\0_______\0\0\0",
                        "\0/o\0\0\0\0\0o\\",
                        f"/o\0\0\0{n}\0\0o\\",
                        "\\o\0\0\0\0\0\0\0o/",
                        "\0\_______/",
                        ]
        return hexagone

    screen = init()

    for j in range(5):
        for i in range(5):
            screen.pasteRectangle(hexaNum(2*(i*5+j)+1), 4*i, j*18)
            screen.pasteRectangle(hexaNum(2*(i*5+j)+2), 2+4*i, 9+j*18)
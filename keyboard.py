import msvcrt

a = b'a'
b = b'b'
c = b'c'
d = b'd'
e = b'e'
f = b'f'
g = b'g'
h = b'h'
i = b'i'
j = b'j'
k = b'k'
l = b'l'
m = b'm'
n = b'n'
o = b'o'
p = b'p'
q = b'q'
r = b'r'
t = b't'
u = b'u'
v = b'v'
w = b'w'
x = b'x'
y = b'y'
z = b'z'

A = b'A'
B = b'B'
C = b'C'
D = b'D'
E = b'E'
F = b'F'
G = b'G'
H = b'H'
I = b'I'
J = b'J'
K = b'K'
L = b'L'
M = b'M'
N = b'N'
O = b'O'
P = b'P'
Q = b'Q'
R = b'R'
T = b'T'
U = b'U'
V = b'V'
W = b'W'
X = b'X'
Y = b'Y'
Z = b'Z'

f1 =    b"\x00;"
f2 =    b"\x00<"
f3 =    b"\x00="
f4 =    b"\x00>"
f5 =    b"\x00?"
f6 =    b"\x00@"
f7 =    b"\x00A"
f8 =    b"\x00B"
f9 =    b"\x00C"
f10 =   b"\x00D"

left =  b"\x00M"
up =    b"\x00H"
right = b"\x00K"
down =  b"\x00P"
delete =b"\x00S"
home =  b"\x00G"
end =   b"\x00O"
pageUp =    b"\x00I"
pageDown =  b"\x00Q"

enter =     b'\r'
backspace = b'\x08'
escape =    b'\x1b'
tab =       b'\t'

class Keyboard:
    def __init__(self):
        self.keypressed = b''
    
    def update(self):
        if msvcrt.kbhit():      # перевірка, чи є натиснута клавіша
            self.keypressed = msvcrt.getch()
            if self.keypressed in set([b'\x00']):
                self.keypressed += msvcrt.getch()
        else: self.keypressed = b''
    
    def isPress(self, key = False):
        return (self.keypressed != b'') if not key else (self.keypressed == key)

keyboard = Keyboard()
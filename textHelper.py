def warpping(text: str, maxSize: int):
    words = text.split()
    lines = [""]
    lineNum = 0
    lineLen = 0
    for word in words:
        size = len(word) +1
        isNotOutLine = lineLen + size < maxSize
        if isNotOutLine:
            lineLen += size
        else:
            lineNum += 1
            lineLen = size
            lines.append("")
            lines[lineNum-1] = lines[lineNum-1].lstrip()
        
        lines[lineNum] = lines[lineNum] + " " + word
    lines[lineNum] = lines[lineNum].lstrip()
    
    return lines

def centering(text: list[str] , maxSize: int):
    new_text = []
    if isinstance(text, str):
        text = [text]
    for line in text:
        l = len(line)
        new_text.append(" "*((maxSize-l)//2)+line)

    return new_text


def righting(text: list[str] , maxSize: int):
    new_text = []
    if isinstance(text, str):
        text = [text]
    for line in text:
        l = len(line)
        new_text.append(" "*(maxSize-l)+line)

    return new_text

def test():
    text = "Привіт, я хочу сказати що ти лох, який не знає чи ця програма працює, тому ти пишеш цей тупий текст що поняти, але якщо ти напишеш найдовше українське слово: рентгеноелектрокардіографічного - то все зламається"

    for line in righting(warpping(text, 30), 30):
        print(line)

if __name__ == "__main__":
    test()
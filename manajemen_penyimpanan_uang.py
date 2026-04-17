data = []

def add(a, b, c):
    if c == 1:
        data.append({"x": a, "y": b})
    else:
        data.append({"x": a, "y": -b})

def calc():
    t = 0
    for i in data:
        t = t + i["y"]
    return t

def show():
    for i in data:
        print(i)
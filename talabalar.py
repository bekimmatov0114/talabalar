talabalar = []
def qosh(ism, guruh, ball):
    talabalar.append({"ism": ism, "guruh": guruh, "ball": ball})
    

def ochir(ism):
    for t in talabalar:
        if t["ism"] == ism:
            talabalar.remove(t)
            return True
    return False
talabalar = []
def qosh(ism, guruh, ball):
    talabalar.append({"ism": ism, "guruh": guruh, "ball": ball})
    

def ochir(ism):
    for t in talabalar:
        if t["ism"] == ism:
            talabalar.remove(t)
            return True
    return False


def qidir(soz):
    return [t for t in talabalar if soz.lower() in t["ism"].lower()]


def saralash():
    return sorted(talabalar, key=lambda t: t["ball"], reverse=True)


if __name__ == "__main__":
    qosh("Aliyev Vali", "DI-301", 78)
    qosh("Karimova Nodira", "DI-301", 92)
    qosh("Toshmatov Sardor", "DI-302", 85)
    qosh("Rahimov Jasur", "DI-302", 64)
    print("O'chirildi:", ochir("Rahimov Jasur"))
    print("Qidiruv:", [t["ism"] for t in qidir("kari")])
    for i, t in enumerate(saralash(), start=1):
        print(f'{i}. {t["ism"]:<18}{t["guruh"]:<8}{t["ball"]}')
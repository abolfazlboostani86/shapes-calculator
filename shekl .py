class ShekleHendesi:
    def __init__(self, esm, adad):
        self.esm = esm
        self.adad = adad

    def motabar(self):
        pass

    def mohit(self):
        pass

    def masahat(self):
        pass

    def show(self):
        pass

    def namayesh(self):
        print("=" * 30)
        print("shekl    :", self.esm)
        print("mohit    :", round(self.mohit(), 2))
        print("masahat  :", round(self.masahat(), 2))
        print("-" * 30)
        self.show()
        print("=" * 30)


class Morabba(ShekleHendesi):
    def __init__(self, zel):
        super().__init__("morabba", [zel])
        self.zel = zel

    def motabar(self):
        return self.zel > 0

    def mohit(self):
        return 4 * self.zel

    def masahat(self):
        return self.zel * self.zel

    def show(self):
        n = int(self.zel)
        if n > 20:
            n = 20
        i = 0
        while i < n:
            print("* " * n)
            i = i + 1


class Mostatil(ShekleHendesi):
    def __init__(self, tool, arz):
        super().__init__("mostatil", [tool, arz])
        self.tool = tool
        self.arz = arz

    def motabar(self):
        return self.tool > 0 and self.arz > 0

    def mohit(self):
        return 2 * (self.tool + self.arz)

    def masahat(self):
        return self.tool * self.arz

    def show(self):
        t = int(self.tool)
        a = int(self.arz)
        if t > 20:
            t = 20
        if a > 20:
            a = 20
        i = 0
        while i < a:
            print("* " * t)
            i = i + 1


class Lozi(ShekleHendesi):
    def __init__(self, zel, ertefa):
        super().__init__("lozi", [zel, ertefa])
        self.zel = zel
        self.ertefa = ertefa

    def motabar(self):
        return self.zel > 0 and self.ertefa > 0 and self.ertefa <= self.zel

    def mohit(self):
        return 4 * self.zel

    def masahat(self):
        return self.zel * self.ertefa

    def show(self):
        n = int(self.zel)
        if n > 10:
            n = 10
        i = 1
        while i <= n:
            print(" " * (n - i) + "* " * i)
            i = i + 1
        i = n - 1
        while i >= 1:
            print(" " * (n - i) + "* " * i)
            i = i - 1


class Dayere(ShekleHendesi):
    def __init__(self, shoa):
        super().__init__("dayere", [shoa])
        self.shoa = shoa

    def motabar(self):
        return self.shoa > 0

    def mohit(self):
        return 2 * 3.14 * self.shoa

    def masahat(self):
        return 3.14 * self.shoa * self.shoa

    def show(self):
        r = int(self.shoa)
        if r > 10:
            r = 10
        y = -r
        while y <= r:
            khat = ""
            x = -r
            while x <= r:
                if x * x + y * y <= r * r:
                    khat = khat + "* "
                else:
                    khat = khat + "  "
                x = x + 1
            print(khat)
            y = y + 1


class Mosalas(ShekleHendesi):
    def __init__(self, a, b, c, ertefa):
        super().__init__("mosalas", [a, b, c, ertefa])
        self.a = a
        self.b = b
        self.c = c
        self.ertefa = ertefa

    def motabar(self):
        if self.a <= 0 or self.b <= 0 or self.c <= 0 or self.ertefa <= 0:
            return False
        if self.a + self.b <= self.c or self.a + self.c <= self.b or self.b + self.c <= self.a:
            return False
        if self.ertefa > self.b or self.ertefa > self.c:
            return False
        return True

    def mohit(self):
        return self.a + self.b + self.c

    def masahat(self):
        return self.a * self.ertefa / 2

    def show(self):
        n = int(self.a)
        if n > 20:
            n = 20
        i = 1
        while i <= n:
            print(" " * (n - i) + "* " * i)
            i = i + 1


while True:
    print("1) morabba  2) mostatil  3) lozi  4) dayere  5) mosalas")
    e = input("shekl ra entekhab konid: ")
    if e not in ["1", "2", "3", "4", "5"]:
        print("eshtebah")
        continue
    while True:
        if e == "1":
            sh = Morabba(float(input("zel: ")))
        elif e == "2":
            sh = Mostatil(float(input("tool: ")), float(input("arz: ")))
        elif e == "3":
            sh = Lozi(float(input("zel: ")), float(input("ertefa: ")))
        elif e == "4":
            sh = Dayere(float(input("shoa: ")))
        else:
            sh = Mosalas(float(input("ghaede: ")), float(input("zel dovom: ")), float(input("zel sevom: ")), float(input("ertefa: ")))
        if sh.motabar():
            break
        print("meghdar haye vared shode:", sh.adad)
        print("in adad ha baraye", sh.esm, "motabar nistand, dobare vared konid")
    sh.namayesh()
    if input("dobare mikhay entekhab koni? (y/n): ") not in ["y", "Y"]:
        break

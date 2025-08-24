class Time:
    def __init__(self, h, m, s):
        self.h = h
        self.m = m
        self.s = s
    def __eq__(self, other):
        return self.h == other.h and self.m == other.m and self.s == other.s

t1 = Time(10, 30, 20)
t2 = Time(10, 30, 20)
print(t1 == t2)

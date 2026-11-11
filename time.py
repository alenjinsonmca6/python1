class Time:
    def __init__(self, h, m, s):
        self.hour = h
        self.minute = m
        self.second = s

    def __add__(self, t):
        h = self.hour + t.hour
        m = self.minute + t.minute
        s = self.second + t.second

        if s >= 60:
            m = m + s // 60
            s = s % 60

        if m >= 60:
            h = h + m // 60
            m = m % 60

        return Time(h, m, s)

    def display(self):
        print("Time:", self.hour, ":", self.minute, ":", self.second)


t1 = Time(2, 45, 50)
t2 = Time(1, 30, 20)

t3 = t1 + t2

t3.display()


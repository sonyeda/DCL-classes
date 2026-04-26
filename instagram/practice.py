class A:
    def a(self):
        print("A1")
class B(A):
    def b(self):
        print("B1")
class C(A):
    def c(self):
        print("C1")
class D(A,B,C):
    def d(self):
        print("D1")
d=D()
d.d()
d.c()
d.b()
d.a()
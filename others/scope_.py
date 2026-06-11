# Variable scope = where a variable is visible and accessible
# Scope resolution = (LEGB) Local -> Enclosed -> Global -> Built-in

from math import e # Built-in Scope

e = 3 # Global scope

def func1():
    e = 2 # Enclosed scope
    def func2():
        e = 1  # Local scope
        print(e)
    func2()

func1()
from sympy import *
x = symbols('x')
f = 2*x + 1

# Ensure show is True (it is by default, but good to be explicit)
p = plot(f, show=True)

# This keeps the window open until you press Enter in the PyCharm console
input("Press Enter to close the plot...")
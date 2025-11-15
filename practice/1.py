import matplotlib.pyplot as plt
import numpy as np

def func(values):
    new_values  = np.zeros(len(values))
    new_values[-1<=values] = 1
    new_values[values>1] = 0
    print(new_values)
    return new_values


def a_not(x_values, y_values,L, dx):
    print("y_values",y_values)
    return (1/(2*L))*np.trapz(y_values, x_values, dx=dx)

    

def main(): 
    x=  np.linspace(-2,2,1001)
    y = func(x)
    L = 2
    dx = 0.00000001
    ans = a_not(x,y,L,dx)

    print(ans)
    plt.plot(x,y)
    plt.show()



main()











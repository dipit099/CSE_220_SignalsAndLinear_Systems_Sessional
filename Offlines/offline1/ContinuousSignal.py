import numpy as np
import matplotlib.pyplot as plt
import os

class ContinuousSignal:
    def __init__(self, func, INF=3):
        self.func = func
        self.INF = INF

    def shift(self, shift):
        shifted_func = lambda t: self.func(t - shift)
        return ContinuousSignal(shifted_func)

    def add(self, other):
        added_func = lambda t: self.func(t) + other.func(t)
        return ContinuousSignal(added_func)

    def multiply(self, other):
        multiplied_func = lambda t: self.func(t) * other.func(t)
        return ContinuousSignal(multiplied_func)

    def multiply_const_factor(self, scaler):
        multiplied_func = lambda t: self.func(t) * scaler
        return ContinuousSignal(multiplied_func)

    def plot_input_signal(self, t_range, path=None, fig_name="Figure 1: Input Continuous Signal",
                          title="Input Continuous Signal", filename="figure5.png", xlabel="t (Time)", ylabel="f(t)", 
                          figsize=(8, 6)):
        t_values = np.linspace(t_range[0], t_range[1], 1000)   
        y_values = [self.func(t) for t in t_values]

        plt.figure(figsize=figsize)
        plt.plot(t_values, y_values)
        plt.xlabel(xlabel)
        plt.ylabel(ylabel)
        plt.title(f"{title}")
        plt.yticks([-1,0,1,2,3,4])  # Set custom y-axis ticks
        plt.figtext(0.5, -0.1, fig_name, ha="center", fontsize=10)
        plt.grid(True)
        # Save the plot to the specified path
        if path:
            if os.path.isdir(path):
                save_path = os.path.join(path, filename)
                plt.savefig(save_path, bbox_inches="tight")
                print(f"Plot saved to {save_path}")
            else:
                print(f"Directory '{path}' does not exist. Plot not saved.")
        
        #plt.show()  # Show the plot after saving

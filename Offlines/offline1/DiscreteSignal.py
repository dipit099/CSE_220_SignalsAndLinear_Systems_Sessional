# DiscreteSignal class
import numpy as np
import matplotlib.pyplot as plt
import os
class DiscreteSignal:
    def __init__(self, INF):
        self.range = INF
        self.values = np.zeros(2*self.range+1)

    def set_value_at_time(self, time,value):
        if(-self.range <= time <= self.range):
            self.values[self.range + time] = value
        else:
            print("Time out of range")

    def shift_signal(self, shift):
        shifted_signal = DiscreteSignal(self.range)
        for i in range(-self.range, self.range+1):
            target_index =(i-shift)
            if(-self.range <= target_index <= self.range):
                shifted_signal.values[i+self.range] = self.values[target_index+self.range]
        return shifted_signal

    def add(self, other):
        if(self.range != other.range):
            print("Ranges are not equal")           
        else:
            new_signal =  DiscreteSignal(self.range)
            new_signal.values = self.values + other.values
            return new_signal

    def multiply(self, other):
        if(self.range != other.range):
            print("Ranges are not equal")           
        else:
            new_signal =  DiscreteSignal(self.range)
            new_signal.values = self.values * other.values
            return new_signal

    def multiply_const_factor(self, scaler):
        new_signal =  DiscreteSignal(self.range)
        new_signal.values = self.values * scaler
        return new_signal

    def plot_input_signal(self, path,  fig_name="Figure 1: Input Discrete Signal",
                          filename="temp.png", title="x[n]",
                            xlabel="n (Time Index)", ylabel="x[n]",figsize=(8, 6)):
        
        plt.figure(figsize=figsize)
        plt.stem(range(-self.range, self.range + 1), self.values)
        plt.xlabel(xlabel)
        plt.ylabel(ylabel)
        plt.title(f"{title}")
        plt.figtext(0.5, -0.05, fig_name, ha="center", fontsize=10)
        plt.grid(True)

        #plt.ylim(0, max(self.values) + 1)
        plt.yticks([-1, 0, 1, 2, 3, 4])
        plt.xticks(range(-self.range, self.range + 1))

        # Save the plot to the specified path
        os.makedirs(path, exist_ok=True)  # Create the directory if it doesn't exist
        save_path = os.path.join(path,filename )
        plt.savefig(save_path)
        #plt.show()  # Show the plot after saving
        print(f"Plot saved to {save_path}")
    
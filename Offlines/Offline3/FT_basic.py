import os
import numpy as np
import matplotlib.pyplot as plt

save_folder ="task1_plots/"
selected_freq = [1,2, 5]

# func 1:
x_values =  np.linspace(-10,10,1000)
sampled_times = x_values


## UPDATEEEEEEEEEEEEEEEE !!!

# parabolic
y_values =  np.where(( x_values>=-2) & (x_values<=2) , x_values**2 , 0)

# triangular func:
#y_values = np.where(( x_values>=-2) & (x_values<=0) , (0.5)* x_values+1 , np.where( (x_values>=0 ) & (x_values<=2) , (-0.5)*x_values +1 , 0 ) )

# # sawtooth func:
#y_values = np.where(( x_values>=-2) & (x_values<=2) , (0.5)* x_values+1 , 0)

# rectangular func:
#y_values= np.where(( x_values>=-2) & (x_values<=2) , 1, 0)





# Plot the original function
plt.figure(figsize=(12, 4))
plt.plot(x_values, y_values, label="Original y = x^2")
plt.title("Original Function (y = x^2)")
plt.xlabel("x")
plt.ylabel("y")
plt.legend()
filename = os.path.join(save_folder, "original_plot.png")
plt.savefig(filename) 
#plt.show()




# Fourier Transform 
def fourier_transform(signal, frequencies, sampled_times):
    num_freqs = len(frequencies)
    ft_result_real = np.zeros(num_freqs)
    ft_result_imag = np.zeros(num_freqs)    
    dx = sampled_times[1] - sampled_times[0]

    for i,freq in enumerate(frequencies):       
        ft_result_real[i] = np.trapezoid(signal * np.cos(2 * np.pi* freq* sampled_times) , dx=dx)
        ft_result_imag[i] = np.trapezoid(signal * np.sin(2 * np.pi* freq* sampled_times) , dx=dx)
        
    #print(ft_result_imag.shape)
    return ft_result_real, -ft_result_imag




ft_data_array = {}
for index,i in enumerate(selected_freq):
    frequencies = np.linspace(-i,i,i*100)

    ft_data = fourier_transform(y_values, frequencies, sampled_times)
    ft_data_array[index] = ft_data

    #  plot the FT data
    plt.figure(figsize=(12, 6))
    plt.plot(frequencies, np.sqrt(ft_data[0]**2 + ft_data[1]**2))
    plt.title("Frequency Spectrum of y = x^2")
    plt.xlabel("Frequency (Hz)")
    plt.ylabel("Magnitude")
    plt.figtext(0.5, 0.01, "Frequency range from -" + str(-i) + " to " + str(i), ha="center", fontsize=10)
    filename = os.path.join(save_folder, f"ft_plot_freq_{i}.png")
    plt.savefig(filename)  
    #plt.show()





# Inverse Fourier Transform 
def inverse_fourier_transform(ft_signal, frequencies, sampled_times):
    n = len(sampled_times)
    reconstructed_signal = np.zeros(n)
    df = frequencies[1] - frequencies[0]
    
    # You have to return only the real part of the reconstructed signal
    for i, time in enumerate(sampled_times):       
        real_part_sum = np.trapezoid(ft_signal[0] * np.cos(2 * np.pi * frequencies * time), dx=df)
        imaginary_part_sum = np.trapezoid(ft_signal[1] * np.sin(2 * np.pi * frequencies * time), dx=df) 
        reconstructed_signal[i] = real_part_sum - imaginary_part_sum
        
    return reconstructed_signal


# Reconstruct the signal from the FT data

for index,i in enumerate(selected_freq):
    frequencies = np.linspace(-i,i,i*100)
    reconstructed_y_values = inverse_fourier_transform(ft_data_array[index], frequencies, sampled_times)
    # Plot the original and reconstructed functions for comparison
    plt.figure(figsize=(12, 4))
    plt.plot(x_values, y_values, label="Original y = x^2", color="blue")
    plt.plot(sampled_times, reconstructed_y_values, label="Reconstructed y = x^2", color="red", linestyle="--")
    plt.title("Original vs Reconstructed Function (y = x^2)")
    plt.xlabel("x")
    plt.ylabel("y")
    plt.legend()
    plt.figtext(0.5, 0.001, "Frequency range from " + str(-i) + " to " + str(i), ha="center", fontsize=10)   
    filename = os.path.join(save_folder, f"reconstructed_plot_freq_{i}.png")
    plt.savefig(filename) 
    #plt.show()
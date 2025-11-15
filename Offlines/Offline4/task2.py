import os
import time
import numpy as np
import matplotlib.pyplot as plt

save_folder = "task2_plots/"



def generate_random_signal(n):
    # Create a random signal of length n
    #print(n)
    return np.random.rand(n)

# def discrete_fourier_transform(signal, samples ):
#     N = len(signal)
#     dft_signal_real = np.zeros(N)
#     dft_signal_imag = np.zeros(N)
#     for k in range(N):
#         # dft_signal[k] = np.sum(signal* np.exp( (-1j * 2 * np.pi * k * samples)/N  ))
#         theta = (2 * np.pi * samples * k) / N
#         dft_signal_real[k] = np.sum(signal * np.cos(theta))
#         dft_signal_imag[k] = np.sum(signal * np.sin(theta))

#     return dft_signal_real, -dft_signal_imag

def discrete_fourier_transform(signal, samples):
    N = len(signal)
    dft_signal_real = np.zeros(N)
    dft_signal_imag = np.zeros(N)
    
    for k in range(N):  # Loop over each frequency component
        real_part = 0
        imag_part = 0
        
        for n in range(N):  # Loop over each sample in the signal
            theta = (2 * np.pi * n * k) / N  # Calculate the angle for each sample
            real_part += signal[n] * np.cos(theta)  # Accumulate real part
            imag_part += signal[n] * np.sin(theta)  # Accumulate imaginary part
        
        # Store the results
        dft_signal_real[k] = real_part
        dft_signal_imag[k] = -imag_part  # The imaginary part in the formula has a negative sign
    
    return dft_signal_real, dft_signal_imag



# def inverse_discrete_fourier_transform(dft_signal , frequencies ):
#     N = len(dft_signal[0])
#     idft_signal = np.zeros(N)
    
#     for n in range(N):
#         theta  = 2 * np.pi * frequencies * n / N
#         real_part = np.sum(dft_signal[0] * np.cos(theta))
#         img_part = np.sum(dft_signal[1] * np.sin(theta))
#         idft_signal[n] = (real_part - img_part)/N
    
#     return idft_signal  

def inverse_discrete_fourier_transform(dft_signal, frequencies):
    N = len(dft_signal[0])  # Assuming dft_signal has shape (2, N)
    idft_signal = np.zeros(N)
    
    # Outer loop for the IDFT signal calculation
    for n in range(N):
        real_part = 0
        img_part = 0
        # Inner loop for summing over frequencies
        for k in range(N):
            theta = 2 * np.pi * frequencies[k] * n / N
            real_part += dft_signal[0][k] * np.cos(theta)
            img_part += dft_signal[1][k] * np.sin(theta)
        
        # Normalize and store the result
        idft_signal[n] = (real_part - img_part) / N
    
    return idft_signal

def fast_fourier_transform(x):
    # recursion
    N = len(x)
    if N <= 1:
        return x
    else:
        X_even = fast_fourier_transform(x[::2])
        X_odd = fast_fourier_transform(x[1::2])
        factor = np.exp(-2j * np.pi * np.arange(N) / N)
        return np.concatenate([X_even + factor[:N // 2] * X_odd,   X_even + factor[N // 2:] * X_odd])
    
    
# Inverse FFT (IFFT) implementation
def inverse_fast_fourier_transform(X):
    N = len(X)
    if N <= 1:
        return X
    else:
        x_even = inverse_fast_fourier_transform(X[::2])
        x_odd = inverse_fast_fourier_transform(X[1::2])
        factor = np.exp(2j * np.pi * np.arange(N) / N)
        return np.concatenate([x_even + factor[:N // 2] * x_odd,     x_even + factor[N // 2:] * x_odd]) / 2


def execution_time_comparison(n ):
    signal = generate_random_signal(n)
    samples = np.arange(n)
    
    #print(f"Signal Length: ",signal)
    start_time = time.perf_counter()
    dft_signal_real, dft_signal_imag = discrete_fourier_transform(signal, samples)
    dft_time = (time.perf_counter() - start_time) * 1  # Convert to milliseconds
    #print(f"DFT Time: {dft_time} ms")
    #dft_times.append(dft_time)

    start_time = time.perf_counter()
    idft_signal = inverse_discrete_fourier_transform((dft_signal_real, dft_signal_imag), samples)
    idft_time = (time.perf_counter() - start_time) * 1 # Convert to milliseconds
    #print(f"IDFT Time: {idft_time} ms")
    #idft_times.append(idft_time)

    start_time = time.perf_counter()
    fft_signal = fast_fourier_transform(signal)
    fft_time = (time.perf_counter() - start_time) * 1  # Convert to milliseconds
    #print(f"FFT Time: {fft_time} ms")
    #fft_times.append(fft_time)

    start_time = time.perf_counter()
    ifft_signal = inverse_fast_fourier_transform(fft_signal)
    ifft_time = (time.perf_counter() - start_time) * 1  # Convert to milliseconds
    #print(f"IFFT Time: {ifft_time} ms")
    #ifft_times.append(ifft_time)

    return dft_time, idft_time, fft_time, ifft_time



# Plotting
def plot_execution_time(power_of_2, y1_values, y2_values, label1, label2, title , x_label , y_label , filename):
    plt.figure(figsize=(6, 6))
    plt.plot(power_of_2, y1_values, label=label1, linestyle='-', marker='o', color='b', markersize=6)
    plt.plot(power_of_2, y2_values, label=label2, linestyle='--', marker='o', color='r', markersize=6)    
    plt.title(title)
    plt.xlabel(x_label)
    plt.ylabel(y_label)

    plt.xscale('log', base=2)
    plt.yscale('log')
    plt.grid(True)
    plt.legend()
    filename = os.path.join(save_folder, filename)
    plt.savefig(filename)
    #plt.show()




sample_len = np.arange(2,9)
power_of_2 = [2**i for i in sample_len]
dft_times, idft_times, fft_times, ifft_times = [], [], [], []


for index, k in enumerate(sample_len):
    sample_size = 2**k
    temp_dft_times, temp_idft_times, temp_fft_times, temp_ifft_times = 0, 0,0,0
    for i in range(10):
        dft_time, idft_time, fft_time, ifft_time = execution_time_comparison(sample_size)
        temp_dft_times += dft_time
        temp_idft_times += idft_time
        temp_fft_times += fft_time
        temp_ifft_times += ifft_time

    dft_times.append(temp_dft_times/10)
    idft_times.append(temp_idft_times/10)
    fft_times.append(temp_fft_times/10)
    ifft_times.append(temp_ifft_times/10)

plot_execution_time(power_of_2,dft_times,fft_times,"DFT","FFT","DFT vs FFT Execution Time","Sample Length","Execution Time (seconds)","dft_vs_fft_execution_time.png")
plot_execution_time(power_of_2,idft_times,ifft_times,"IDFT","IFFT","IDFT vs IFFT Execution Time","Sample Length","Execution Time (seconds)","idft_vs_ifft_execution_time.png")


# DFT VS FFT in table
# print("DFT vs FFT Execution Time")
# print("Sample Length\tDFT Time (s)\t\tFFT Time (s)")
# for i in range(len(dft_times)):
#     print(f"{power_of_2[i]}\t\t{dft_times[i]}\t{fft_times[i]}")

# # IDFT VS IFFT in table
# print("IDFT vs IFFT Execution Time")
# print("Sample Length\tIDFT Time (s)\t\tIFFT Time (s)")
# for i in range(len(dft_times)):
#     print(f"{power_of_2[i]}\t\t{idft_times[i]}\t{ifft_times[i]}")

# print(dft_times)

# print(np.log(dft_times))

import os
import scipy.signal as signal
import numpy as np
import matplotlib.pyplot as plt
save_folder= "task1_plots/"

n=50
samples = np.arange(n) 
frequencies = samples 

sampling_rate=100
wave_velocity=8000


noise_freqs = [15, 30, 45]  # Default noise frequencies in Hz
amplitudes = [0.5, 0.3, 0.1]  # Default noise amplitudes
noise_freqs2 = [10, 20, 40] 
amplitudes2 = [0.3, 0.2, 0.1]

# noise_freqs = [15, 10, 20, 30, 45]  # Default noise frequencies in Hz
# amplitudes = [0.5, 1,2, 3, 1]  # Default noise amplitudes
# noise_freqs2 = [10, 15, 25 , 20, 40] 
# amplitudes2 = [0.3, 0.2, 4, 2, 0.1]


def generate_signals(frequency=5):  
     # Discrete sample indices
    dt = 1 / sampling_rate  # Sampling interval in seconds
    time = samples * dt  # Time points corresponding to each sample

    # Original clean signal (sinusoidal)
    original_signal = np.sin(2 * np.pi * frequency * time)

    # Adding noise
    noise_for_sigal_A = sum(amplitude * np.sin(2 * np.pi * noise_freq * time)
                for noise_freq, amplitude in zip(noise_freqs, amplitudes))
    noise_for_sigal_B = sum(amplitude * np.sin(2 * np.pi * noise_freq * time)
                for noise_freq, amplitude in zip(noise_freqs2, amplitudes2))
    signal_A = original_signal + noise_for_sigal_A 
    noisy_signal_B = signal_A + noise_for_sigal_B

    # Applying random shift

    #UPDATEEEEEEEEEEEEE
    #shift_samples = -9
    shift_samples = np.random.randint(-n // 2, n // 2)  # Random shift
    print(f"Shift Samples: {shift_samples}")
    signal_B = np.roll(noisy_signal_B, shift_samples)
    
    return signal_A, signal_B


def discrete_fourier_transform(signal, samples ):
    N = len(signal)
    dft_signal_real = np.zeros(N)
    dft_signal_imag = np.zeros(N)
    for k in range(N):
        # dft_signal[k] = np.sum(signal* np.exp( (-1j * 2 * np.pi * k * samples)/N  ))
        theta = (2 * np.pi * samples * k) / N
        dft_signal_real[k] = np.sum(signal * np.cos(theta))
        dft_signal_imag[k] = np.sum(signal * np.sin(theta))

    return dft_signal_real, -dft_signal_imag



def inverse_discrete_fourier_transform(dft_signal , frequencies ):
    N = len(dft_signal[0])
    idft_signal = np.zeros(N)
    
    for n in range(N):
        theta  = 2 * np.pi * frequencies * n / N
        real_part = np.sum(dft_signal[0] * np.cos(theta))
        img_part = np.sum(dft_signal[1] * np.sin(theta))
        idft_signal[n] = (real_part - img_part)/N
    
    return idft_signal  



def plot_signal( x_values, y_values, title, x_label , y_label , color, filename):
   
    plt.figure(figsize=(6, 6))
    plt.stem(x_values, y_values, linefmt=f"{color}-", markerfmt=f"{color}o", basefmt=" ")
    plt.xlabel(x_label)
    plt.ylabel(y_label)
    plt.title(title)
    filename = os.path.join(save_folder,filename )   
    plt.savefig(filename)
    #plt.show()
    



signal_A , signal_B =  generate_signals()

plot_signal(samples, signal_A, "Signal A (Station A)", "Sample Index", "Amplitude", "b", "Signal A")


dft_signal_A  = discrete_fourier_transform(signal_A, samples)

plot_signal(frequencies, np.sqrt(dft_signal_A[0]**2 + dft_signal_A[1]**2), 'Frequency Spectrum of Signal A', 'Frequency (Hz)', 'Magnitude', 'b','Frequency Spectrum of Signal A')


plot_signal(samples, signal_B, "Signal B (Station B)", "Sample Index", "Amplitude", "r" , 'Signal B')

dft_signal_B = discrete_fourier_transform(signal_B,  samples)

plot_signal(frequencies, np.sqrt(dft_signal_B[0]**2 + dft_signal_B[1]**2), 'Frequency Spectrum of Signal B', 'Frequency (Hz)', 'Magnitude', 'r' , 'Frequency Spectrum of Signal B')


dft_signal_B_conj_real = dft_signal_B[0]
dft_signal_B_conj_img = -dft_signal_B[1]

dft_signal_B_conj = (dft_signal_B_conj_real, dft_signal_B_conj_img)

multiplied_signal_real = dft_signal_A[0] * dft_signal_B_conj[0] - dft_signal_A[1] * dft_signal_B_conj[1]
multiplied_signal_img = dft_signal_A[0] * dft_signal_B_conj[1] + dft_signal_A[1] * dft_signal_B_conj[0]

multiplied_full_signal = (multiplied_signal_real, multiplied_signal_img)


# Cross Correlation
cross_correlation = inverse_discrete_fourier_transform(multiplied_full_signal,  frequencies)
final_signal  = cross_correlation
### 0 to N/2 -> i to -i
### N/2 to N-1 -> i to N-i

shifted_index = np.array([i for i  in range(-n//2, n//2)])
first_half = np.flip(final_signal[:n//2+1])
second_half =  np.flip(final_signal[n//2+1:])
final_signal_aligned = np.concatenate((first_half, second_half))

# print("Final Signal Aligned")
# for i in range(len(final_signal_aligned)):
#     print(f"index  {shifted_index[i]} -> Final Signal: {final_signal_aligned[i]}")

plot_signal(shifted_index, final_signal_aligned, "DFT-based Cross Correlation ", "Lag(Samples)", "Correlation", "g", "Cross Correlation of Signal A and Signal B")

peak_index =0
for i in range(len(final_signal_aligned)):
    if final_signal_aligned[i] == max(np.abs(final_signal_aligned)):
        peak_index = i
        break



# print(f"Peak Index: {peak_index}")
actual_time = (peak_index - n//2)
print(f"Found shifted amount : {actual_time} ")
print(f"Velocity: {wave_velocity} m/s")
distance = (abs(actual_time) * wave_velocity)/sampling_rate
print(f"Distance: {distance} m")


# filtering



def filtering( dft_signal ,title ,  x_label , y_label , filename,cutoff=10,sampling_rate=sampling_rate, order=3  ):
    dft_signal_magnitude  = np.sqrt(dft_signal[0]**2 + dft_signal[1]**2)
    #print(len(dft_signal_magnitude))
    filtered_dft_signal_real = dft_signal[0].copy()
    filtered_dft_signal_img = dft_signal[1].copy()
    #print(f"Length of DFT Signal: {(dft_signal_magnitude)}")


    for i in range(len(dft_signal_magnitude)):
        
        # if(dft_signal_magnitude[i]> dft_signal_magnitude[i-1] and dft_signal_magnitude[i]> dft_signal_magnitude[i+1]):
        #     filtered_dft_signal_real[i]=0
        #     filtered_dft_signal_img[i] =0

        # # if(dft_signal_magnitude[i] <= 15 ):
        # #     filtered_dft_signal_real[i]=0
        # #     filtered_dft_signal_img[i] =0
        peak_magnitude = np.max(dft_signal_magnitude)  # Peak magnitude
        peak_frequency_index = np.argmax(dft_signal_magnitude)  # Index of the peak
        #peak_frequency = frequencies[peak_frequency_index]  # Peak frequency
        threshold_value = 0.70 * peak_magnitude  # Threshold as 60% of peak magnitude
        
        if dft_signal_magnitude[i] < threshold_value:
            filtered_dft_signal_real[i] = 0
            filtered_dft_signal_img[i] = 0
        else:
            # Optionally, you can keep values if above threshold
            pass

    filtered_dft_signal = (filtered_dft_signal_real, filtered_dft_signal_img)
    filtered_signal = inverse_discrete_fourier_transform(filtered_dft_signal, frequencies)
    plot_signal(samples, filtered_signal, title, x_label, y_label, "b", filename)

    #  explain the impact of filtering.
    return filtered_signal




filtered_signal_A =  filtering(dft_signal_A, "Filtered Signal A", "Sample Index", "Amplitude", "Filtered Signal A")
filtered_signal_B =  filtering(dft_signal_B, "Filtered Signal B", "Sample Index", "Amplitude", "Filtered Signal B")


dft_filtered_signal_A = discrete_fourier_transform(filtered_signal_A, samples)
dft_filtered_signal_B = discrete_fourier_transform(filtered_signal_B, samples)

plot_signal(frequencies, np.sqrt(dft_filtered_signal_A[0]**2 + dft_filtered_signal_A[1]**2), 'Frequency Spectrum of Filtered Signal A', 'Frequency (Hz)', 'Magnitude', 'b','Frequency Spectrum of Filtered Signal A')
plot_signal(frequencies, np.sqrt(dft_filtered_signal_B[0]**2 + dft_filtered_signal_B[1]**2), 'Frequency Spectrum of Filtered Signal B', 'Frequency (Hz)', 'Magnitude', 'r','Frequency Spectrum of Filtered Signal B')


dft_filtered_signal_B_conj_real = dft_filtered_signal_B[0]
dft_filtered_signal_B_conj_img = -dft_filtered_signal_B[1]
dft_filtered_signal_B_conj = (dft_filtered_signal_B_conj_real, dft_filtered_signal_B_conj_img)  
multiplied_filtered_signal_real = dft_filtered_signal_A[0] * dft_filtered_signal_B_conj[0] - dft_filtered_signal_A[1] * dft_filtered_signal_B_conj[1]
multiplied_filtered_signal_img = dft_filtered_signal_A[0] * dft_filtered_signal_B_conj[1] + dft_filtered_signal_A[1] * dft_filtered_signal_B_conj[0]
multiplied_filtered_full_signal = (multiplied_filtered_signal_real, multiplied_filtered_signal_img)
cross_correlation_filtered = inverse_discrete_fourier_transform(multiplied_filtered_full_signal, frequencies)
final_signal_filtered = cross_correlation_filtered


shifted_index = np.array([i for i  in range(-n//2, n//2)])
first_half_filtered = np.flip(final_signal_filtered[:n//2+1])
second_half_filtered =  np.flip(final_signal_filtered[n//2+1:])
final_signal_aligned_filtered = np.concatenate((first_half_filtered, second_half_filtered))
plot_signal(shifted_index, final_signal_aligned_filtered, "DFT-based Cross Correlation of Filtered Signals", "Lag(Samples)", "Correlation", "g", "Cross Correlation of Filtered Signal A and Signal B")

# for i in range(len(final_signal_aligned_filtered)):
#     print(f"index  {shifted_index[i]} -> Final Signal: {final_signal_aligned_filtered[i]}")

peak_index_filtered =[]

for i in range(len(final_signal_aligned_filtered)):
    if final_signal_aligned_filtered[i] == max(final_signal_aligned_filtered):
        peak_index_filtered.append(i)
        #break


#print(f"Peak Index after filtering: {peak_index_filtered}")
for peak in peak_index_filtered:
    time = (peak - n//2)
    print(f"Found shifted amount after filtering: {time} ")
    #print(f"Velocity: {wave_velocity} m/s")
    #distance = (abs(time) * wave_velocity)/sampling_rate
    print(f"Distance after filtering: {distance} m")

# Conclusion:
# Proper filtering improves cross-correlation by removing noise and irrelevant frequencies, making the shift more accurate and meaningful.
# Over-filtering or incorrectly chosen filters can distort the signal and lead to misleading or incorrect cross-correlation results.

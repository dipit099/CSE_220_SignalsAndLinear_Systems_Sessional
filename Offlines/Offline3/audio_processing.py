import numpy as np
import scipy.io.wavfile as wavfile
import matplotlib.pyplot as plt
save_folder ="task2_plots/"
# Step 1: Load the audio file
sample_rate, data = wavfile.read('buzzjc.wav')
data = data / np.max(np.abs(data))  # Normalize to -1 to 1

# If stereo, convert to mono by averaging channels
if len(data.shape) > 1:
    data = data.mean(axis=1)

# Step 1.1: Plot the original audio signal in the time domain
plt.figure(figsize=(12, 4))
time = np.linspace(0, len(data) / sample_rate, num=len(data))
plt.plot(time, data)
plt.title("Original Audio Signal (Time Domain)")
plt.xlabel("Time (s)")
plt.ylabel("Amplitude")
figname = save_folder + "original_audio_signal.png"
plt.savefig(figname)
#plt.show()


# Set parameters for interval sampling and FT
interval_step = 1  # Adjust for sampling every 'interval_step' data points  
data_sampled = data[::interval_step]
max_time = len(data_sampled) / (sample_rate / interval_step)
sampled_times = np.linspace(0, max_time, num=len(data_sampled))


max_freq = sample_rate / (2 * interval_step)
print("Nyquist frequency: ", max_freq)
num_freqs = len(data_sampled)
frequencies = np.linspace(0, max_freq, num=num_freqs)
print("freqs", frequencies[0], frequencies[-1])
print("times", sampled_times[0], sampled_times[-1])
print("difference betn freqs", frequencies[1] - frequencies[0])
print("difference betn times", sampled_times[1] - sampled_times[0])



# Step 2: Apply Fourier Transform using trapezoidal integration
def fourier_transform(signal, frequencies, sampled_times):
    num_freqs = len(frequencies)
    ft_result_real = np.zeros(num_freqs)
    ft_result_imag = np.zeros(num_freqs)    
    dx = sampled_times[1] - sampled_times[0]

    for i,freq in enumerate(frequencies):
        #print("i",i) 
        #print("freq",freq)
        # for j, time in enumerate(sampled_times):
        #     ft_result_real[i] += signal[j] * np.cos(2 * np.pi* freq* time) * dt
        #     ft_result_imag[i] += signal[j] * np.sin(2 * np.pi* freq* time) * dt
        #using trapezoid
        ft_result_real[i] = np.trapezoid(signal * np.cos(2 * np.pi* freq* sampled_times) , dx=dx)
        ft_result_imag[i] = np.trapezoid(signal * np.sin(2 * np.pi* freq* sampled_times) , dx=dx)
        
    #print(ft_result_imag.shape)
    return ft_result_real, -ft_result_imag
        



# Apply FT with trapezoidal integration
ft_data = fourier_transform(data_sampled, frequencies, sampled_times)

# Step 2.1: Visualize the frequency spectrum
plt.figure(figsize=(12, 6))
plt.plot(frequencies, np.sqrt(ft_data[0]**2 + ft_data[1]**2))
plt.title("Frequency Spectrum of the Audio Signal (Custom FT with Trapezoidal Integration)")
plt.xlabel("Frequency (Hz)")
figname = save_folder + "frequency_spectrum.png"
plt.ylabel("Magnitude")
plt.show()



print(frequencies.shape)
print(ft_data[0].shape)
# print(frequencies[0] , frequencies[-1])
# print(ft_data[0][0], ft_data[0][-1])



# Step 3: Filter out unwanted noise frequencies
filtered_ft_data= np.zeros((2, num_freqs))
filtered_ft_data[0] = ft_data[0].copy()
filtered_ft_data[1] = ft_data[1].copy()
# Try to filter out the frequencies for which you get the best result.
filtered_ft_data[0] = np.where((frequencies >= 0) & (frequencies <= 1000),0, filtered_ft_data[0])
filtered_ft_data[1] = np.where((frequencies >= 0) & (frequencies <= 1000),0, filtered_ft_data[1])


# Step 3.1: Visualize the filtered frequency spectrum
plt.figure(figsize=(12, 6))
plt.plot(frequencies, np.sqrt(filtered_ft_data[0]**2 + filtered_ft_data[1]**2))
plt.title("Filtered Frequency Spectrum (Unwanted Frequencies Removed)")
plt.xlabel("Frequency (Hz)")
plt.ylabel("Magnitude")
figname = save_folder + "filtered_frequency_spectrum.png"
plt.savefig(figname)
#plt.show()



# Step 4: Apply Inverse Fourier Transform using trapezoidal integration
def inverse_fourier_transform(ft_signal, frequencies, sampled_times):
    n = len(sampled_times)
    reconstructed_signal = np.zeros(n)
    df = frequencies[1] - frequencies[0]
    
    # You have to return only the real part of the reconstructed signal
    for i, time in enumerate(sampled_times):
        # for j, freq in enumerate(frequencies):
        #     reconstructed_signal[i] += ( ft_signal[0][j] * np.cos(2* np.pi * freq * time) 
        #     - ft_signal[1][j] * np.sin(2* np.pi * freq * time) ) * df
        reconstructed_signal[i] = (np.trapezoid(ft_signal[0] * np.cos(2 * np.pi * frequencies * time) , dx=df ) - np.trapezoid(ft_signal[1] * np.sin(2 * np.pi * frequencies * time) , dx=df)) 
                                                                  
    return reconstructed_signal




# Step 4.1: Reconstruct the signal using IFT
filtered_data = inverse_fourier_transform(filtered_ft_data, frequencies, sampled_times)

# Step 4.2: Plot the reconstructed audio signal
plt.figure(figsize=(12, 4))
plt.plot(sampled_times, filtered_data)
plt.title("Reconstructed (Denoised) Audio Signal (Time Domain)")
plt.xlabel("Time (s)")
plt.ylabel("Amplitude")
figname = save_folder + "reconstructed_audio_signal.png"
plt.savefig(figname)
#plt.show()

# Step 5: Normalize and save the denoised audio
filtered_data = np.int16(filtered_data / np.max(np.abs(filtered_data)) * 32767)  # Convert to int16 format for WAV
# save in a folder
wavfile.write(save_folder+f'/denoised_audio.wav', sample_rate, filtered_data)


print("Denoised audio saved as 'denoised_audio.wav'")




import numpy as np
import cmath
# Example usage
x = 123
y = 456

#converting to digit arrays(discrete signal)
x_digits = [int(digit) for digit in str(x)]

y_digits = [int(digit) for digit in str(y)]



    
def twiddle_factor(N,sign=-1):
    factor = cmath.exp(sign*1j * (2 * np.pi / N)) 
    return complex(round(factor.real, 15), round(factor.imag, 15)) # handling precision


def FFT(time_domain_signal):
    if(len(time_domain_signal)==1):
        return time_domain_signal
    
    time_domain_signal_at_even_indices = time_domain_signal [::2]
    time_domain_signal_at_odd_indices = time_domain_signal [1::2]

    even_FFT=FFT(time_domain_signal_at_even_indices)
    odd_FFT=FFT(time_domain_signal_at_odd_indices)

    N = len(time_domain_signal)

    fft_result = np.zeros(N, dtype=complex)

    for k in range(N//2):
        tdl_fct = twiddle_factor(N) ** k

        fft_result[k] = even_FFT[k] + tdl_fct * odd_FFT[k]
        fft_result[k+N//2] = even_FFT[k] - tdl_fct * odd_FFT[k] 

    return fft_result

def inverse_fft(frequency_domain_signal):
    N = len(frequency_domain_signal)
    if N == 1:
        return frequency_domain_signal
    
    even_part = frequency_domain_signal[::2]
    odd_part = frequency_domain_signal[1::2]
    
    even_IFFT = inverse_fft(even_part)
    odd_IFFT = inverse_fft(odd_part)
    
    ifft_result = np.zeros(N, dtype=complex)
    
    for k in range(N // 2):
        tdl_fct = twiddle_factor(N,sign=1) ** k
        ifft_result[k] = even_IFFT[k] + tdl_fct * odd_IFFT[k]
        ifft_result[k + N // 2] = even_IFFT[k] - tdl_fct * odd_IFFT[k]
    
    return ifft_result

def IFFT(frequency_domain_signal):
    N = len(frequency_domain_signal)
    # Compute the IFFT
    ifft_result = inverse_fft(frequency_domain_signal)
    # Scale the result by 1/N
    return [x / N for x in ifft_result]


def calculate_cross_correlation(signal_a, signal_b):
    FFT_A=FFT(signal_a)
    FFT_B=FFT(signal_b)
    cross_correlation= IFFT(FFT_A* np.conj(FFT_B))

    x_range= np.linspace(0,len(cross_correlation)-1, len(cross_correlation))
    x_range[x_range> len(x_range)/2]-= len(x_range)
    x_range=-x_range

    return cross_correlation, x_range

def sample_lag_detection(cross_correlation, x_range):
    return int(x_range[np.argmax(np.abs(cross_correlation))])


# padding
x_digits += [0] * (len(y_digits) - len(x_digits))
y_digits += [0] * (len(x_digits) - len(y_digits))

# doing polynomial multiplication
x_fft = FFT(x_digits)
y_fft = FFT(y_digits)
result_fft = x_fft * y_fft
result = IFFT(result_fft)
print(result)





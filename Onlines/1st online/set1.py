import numpy as np
import matplotlib.pyplot as plt

INF = 8

def plot(
        signal, 
        title=None, 
        y_range=(-1, 3), 
        figsize = (8, 3),
        x_label='n (Time Index)',
        y_label='x[n]',
        saveTo=None
    ):
    plt.figure(figsize=figsize)
    plt.xticks(np.arange(-INF, INF + 1, 1))
    
    y_range = (y_range[0], max(np.max(signal), y_range[1]) + 1)
    # set y range of 
    plt.ylim(*y_range)
    plt.stem(np.arange(-INF, INF + 1, 1), signal)
    plt.title(title)
    plt.xlabel(x_label)
    plt.ylabel(y_label)
    plt.grid(True)
    if saveTo is not None:
        plt.savefig(saveTo)
    # plt.show()

def init_signal():
    return np.zeros(2 * INF + 1)


def time_shift_signal(x : np.ndarray, k : int) -> np.ndarray:
    # implement this function     
    #("time shift")
    if(k>0):
        zeroArr = np.zeros(k)
        arr = x[0:16-k+1]
        arr = np.concatenate((zeroArr,arr))
        #print("size of arr ", np.size(arr))
        return arr 
    else:
        k=k*(-1)   # careful about neg value
        zeroArr = np.zeros(k)
        arr =x[k:17]
        arr = np.concatenate((arr,zeroArr))
        #print("size of arr ", np.size(arr))
        return arr 
       
   
    
def time_scale_signal(x : np.ndarray, k : int) -> np.ndarray:
    arr = x[::k]   ## k interval por por value gula nibe starting from 0 index
    rem = 17-np.size(arr)
    rem = int(rem/2)   # VVI part
    zeroArr = np.zeros(rem)
    arr = np.concatenate((zeroArr,arr,zeroArr))
    return arr
    


def main():
    img_root_path = '.'
    signal = init_signal()
    signal[INF] = 1
    signal[INF+1] = .5
    signal[INF-1] = 2
    signal[INF + 2] = 1
    signal[INF - 2] = .5

    plot(signal, title='Original Signal(x[n])', saveTo=f'{img_root_path}/x[n].png')

    plot(time_shift_signal(signal, 2), title='x[n-2]', saveTo=f'{img_root_path}/x[n-2].png')
    
    plot(time_shift_signal(signal, -2), title='x[n+2]', saveTo=f'{img_root_path}/x[n+2].png')
    
    plot(time_shift_signal(signal, 0), title='x[n+0]', saveTo=f'{img_root_path}/x[n+0].png')
    
    plot(time_scale_signal(signal, 2), title='x[2n]', saveTo=f'{img_root_path}/x[2n].png')
    
    plot(time_scale_signal(signal, 1), title='x[1n]', saveTo=f'{img_root_path}/x[1n].png')
    
        

main()
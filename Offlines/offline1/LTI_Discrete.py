from DiscreteSignal import DiscreteSignal
import numpy as np
import matplotlib.pyplot as plt

# LTI_Discrete class
class LTI_Discrete:
    def __init__(self, impulse_response):
        self.impulse_response = impulse_response
    
    def linear_combination_of_impulses(self, input_signal):
        impulses = {}
        for i in range(-input_signal.range, input_signal.range+1):
            value =  input_signal.values[i+input_signal.range]
            if(value != 0):
                impulses[i] = value  # map er moto using 
       # print("impulses",impulses)
        return impulses  # x[-5], x[-4], x[-3], x[-2], x[-1], x[0], x[1], x[2], x[3], x[4]

    def output(self, input_signal):
        impluses = self.linear_combination_of_impulses(input_signal) # what is self na use kori??
        output_signal = DiscreteSignal(input_signal.range)  # 1D array with zeroes
        shifted_impulse_response={}
        
        for k, coefficient in impluses.items():
            shifted_impulse_response[k] = self.impulse_response.shift_signal(k)
            #print(f"shifted_impulse_response for h[n-{k}]",shifted_impulse_response[k].values)
            output_signal.values += coefficient * shifted_impulse_response[k].values  # using shifted impulse range values
        return shifted_impulse_response,output_signal   
        # h[-5], h[-4], h[-3], h[-2], h[-1], h[0], h[1], h[2], h[3], h[4] & full final array after summation
    

    def plot_impulse_responses(
        self,  
        input_signal,      
        fig_name,
        path="Offlines/offline1/discrete_fig/",
        filename="figure2.png",
        main_title="Impulses multiplied by coefficients",  
        yticks=[-1, 0, 1, 2, 3, 4],      
    ):
        impulses = self.linear_combination_of_impulses(input_signal)
        fig, axs = plt.subplots(4, 3, figsize=(15, 10))
        fig.suptitle(main_title, fontsize=16)
        
        axs = axs.flatten()
        INF = input_signal.range
        
        n_range = range(-INF, INF + 1)
        #print("n_range",n_range)
        sum_of_values = np.zeros(2 * INF + 1)
        
        Unit_Impulse = DiscreteSignal(INF)
        Unit_Impulse.set_value_at_time(0, 1)

        for i, k in enumerate(n_range):   # index and value
            if k in impulses:
                coeff = impulses[k]
                shifted_impulse = Unit_Impulse.shift_signal(k).multiply_const_factor(coeff)
                #print(f"shifted_impulse for \\delta[n-{k}]",shifted_impulse.values)                
                axs[i].stem(np.arange(-INF, INF + 1), shifted_impulse.values, linefmt="k-", markerfmt="ko", basefmt=" ")
                axs[i].set_title(f"$\\delta[n - ({k})] \\times x[{k}]$")
                sum_of_values += shifted_impulse.values
            else:
                axs[i].stem(np.arange(-INF, INF + 1), np.zeros(2 * INF + 1), linefmt="k-", markerfmt="ko", basefmt=" ")
                axs[i].set_title(f"$\\delta[n - ({k})] \\times x[{k}]$")

            axs[i].set_xlabel("n (Time Index)")
            axs[i].set_ylabel("x[n]")
            axs[i].set_yticks(yticks)
            axs[i].set_xticks(np.arange(-INF, INF + 1))
            axs[i].grid(True)
        
        axs[-1].stem(np.arange(-INF, INF + 1), sum_of_values, linefmt="k-", markerfmt="ko", basefmt=" ")
        axs[-1].set_title("Sum")
        axs[-1].set_xlabel("n (Time Index)")
        axs[-1].set_ylabel("x[n]")
        axs[-1].set_yticks(yticks)
        axs[-1].set_xticks(np.arange(-INF, INF + 1))
        axs[-1].grid(True)

        plt.subplots_adjust(hspace=0.5, wspace=0.3)
        save_path = f"{path}{filename}"
        plt.savefig(save_path, bbox_inches="tight")
        #plt.show()
        plt.close()
        print(f"Figure saved at {save_path}")


    def plot_output_signal(
        self,
        input_signal,
        fig_name,
        filename="figure4.png",
        path="Offlines/offline1/discrete_fig/",       
        main_title="Response of Output Signal",
        yticks=[-1, 0, 1, 2, 3, 4]
    ):
        fig, axs = plt.subplots(4, 3, figsize=(15, 10))
        fig.suptitle(main_title, fontsize=16)
        axs = axs.flatten()
        INF = input_signal.range

        impulses = self.linear_combination_of_impulses(input_signal)
        shifted_impulse_response,output_signal = self.output(input_signal)  
        #print("output_signal",output_signal.values)
        
        # print("Shifted Impulse Responses:")
        # for shift, response in shifted_impulse_response.items():
        #     print(f"h[n - ({shift})] * coefficient:", response.values)
        

        n_range = range(-INF, INF + 1)
        sum_of_values = np.zeros(2 * INF + 1)
        
        for i, k in enumerate(n_range):
            if k in impulses:
                # shifted_values = np.zeros(2 * INF + 1)
                # shifted_values[k + INF] = output_signal.values[k + INF]
                coeff = impulses[k]
                response = shifted_impulse_response[k].values
                #print(f"response for h[n-{k}]",response)
                sum_of_values += response*coeff
                axs[i].stem(np.arange(-INF, INF + 1),response*coeff , linefmt="k-", markerfmt="ko", basefmt=" ")
                axs[i].set_title(f"h[n - ({k})] * x[{k}]")
            else:
                axs[i].stem(np.arange(-INF, INF + 1), np.zeros(2 * INF + 1), linefmt="k-", markerfmt="ko", basefmt=" ")
                axs[i].set_title(f"h[n - ({k})] * x[{k}]")

            axs[i].set_xlabel("n (Time Index)")
            axs[i].set_ylabel("y[n]")
            axs[i].set_yticks(yticks)
            axs[i].set_xticks(np.arange(-INF, INF + 1))
            axs[i].grid(True)

        axs[-1].stem(np.arange(-INF, INF + 1), sum_of_values, linefmt="k-", markerfmt="ko", basefmt=" ")
        axs[-1].set_title("Output = Sum")
        axs[-1].set_xlabel("n (Time Index)")
        axs[-1].set_ylabel("y[n]")
        axs[-1].set_yticks(yticks)
        axs[-1].set_xticks(np.arange(-INF, INF + 1))
        axs[-1].grid(True)

        plt.subplots_adjust(hspace=0.5, wspace=0.3)
        save_path = f"{path}{filename}"
        plt.savefig(save_path, bbox_inches="tight")
        # plt.show()  # Uncomment if you want to display the plot
        plt.close()
        print(f"Figure saved at {save_path}")

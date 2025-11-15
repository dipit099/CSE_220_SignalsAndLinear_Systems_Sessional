from ContinuousSignal import ContinuousSignal
import numpy as np
import matplotlib.pyplot as plt

class LTI_Continuous:
    def __init__(self, impulse_response):
        self.impulse_response = impulse_response

    def linear_combination_of_impulses(self, input_signal, delta):
        impulses = []
        coefficients = []
        time_range = np.arange(-input_signal.INF, input_signal.INF, delta)

        for time in time_range:
            impulse = ContinuousSignal(lambda t, time=time, delta=delta: (1 / delta) * ((time <= t) & (t <= time + delta)))
            coefficient = input_signal.func(time) if abs(time) >= 1e-8 else 1.0
            impulses.append(impulse)
            coefficients.append(coefficient)
        
        return impulses, coefficients  # delta[t-()]  ....  x[-6],... 
    
    def output_approx(self, input_signal, delta):
        impulses_responses = []
        output_signal = ContinuousSignal(lambda t: 0)
        time_range = np.arange(-input_signal.INF, input_signal.INF, delta)

        for time in time_range:
            coefficient = input_signal.func(time) if abs(time) >= 1e-8 else 1.0
            shifted_impulse_response = self.impulse_response.shift(time).multiply_const_factor(coefficient * delta)
            impulses_responses.append(shifted_impulse_response)
            output_signal = output_signal.add(shifted_impulse_response)
            
        return output_signal, impulses_responses
    

    def plot_impulse_input(self, signal, delta, saveTo=None, fig_name="Figure", xlabel="t (Time)", ylabel="x(t)", yticks=[0, 0.5, 1]):
        impulses, coefficients = self.linear_combination_of_impulses(signal, delta)
        num_cols = 3
        num_plots = len(impulses) + 1
        num_rows = (num_plots + num_cols - 1) // num_cols
        time_range = np.linspace(-signal.INF, signal.INF + 1, 1000)
        input_signal_values = np.zeros(1000)

        fig, axs = plt.subplots(num_rows, num_cols, figsize=(12, 12))
        fig.suptitle(fig_name)
        plt.subplots_adjust(hspace=1.5, wspace=1)
        axs = axs.flatten()
        delta_multiple = -(1 / delta) * signal.INF

        for i in range(len(impulses)):
            impulse_response_values = np.vectorize(impulses[i].func)(time_range) * coefficients[i] * delta
            input_signal_values += impulse_response_values
            axs[i].plot(time_range, impulse_response_values)
            axs[i].set_title(f'$\\delta(t - ({delta_multiple}\\nabla)) x({delta_multiple}\\nabla) \\nabla$')
            axs[i].set_xlabel(xlabel)
            axs[i].set_ylabel(ylabel)
            axs[i].set_yticks(yticks)
            axs[i].grid(True)
            delta_multiple += 1

        sum_index = len(impulses)
        axs[sum_index].plot(time_range, input_signal_values, label='Sum')
        axs[sum_index].set_xlabel(xlabel)
        axs[sum_index].set_ylabel(ylabel)
        axs[sum_index].grid(True)
        axs[sum_index].set_title('Reconstructed Signal')
        fig.tight_layout()
        if saveTo is not None:
            plt.savefig(saveTo)
            print(f"Figure saved at {saveTo}")

    def input_with_varying_delta(self, signal, saveTo=None, fig_name="Figure", xlabel="t (Time)", ylabel="x(t)", yticks=[0, 0.5, 1]):
        fig, axs = plt.subplots(2, 2, figsize=(10, 8))
        fig.suptitle(fig_name, fontsize=14)
        plt.subplots_adjust(hspace=0.8, wspace=0.4)
        axs = axs.flatten()
        time_range = np.linspace(-signal.INF, signal.INF + 1, 1000)
        actual_signal_values = np.vectorize(signal.func)(time_range)
        delta_values = [0.5, 0.1, 0.05, 0.01]

        for i, delta in enumerate(delta_values):
            impulses, coefficients = self.linear_combination_of_impulses(signal, delta)
            reconstructed_signal_values = np.zeros_like(time_range)

            for impulse, coefficient in zip(impulses, coefficients):
                reconstructed_signal_values += np.vectorize(impulse.func)(time_range) * coefficient * delta
            
            axs[i].plot(time_range, reconstructed_signal_values, label='Reconstructed')
            axs[i].plot(time_range, actual_signal_values, label='x(t)', color='orange')
            axs[i].set_title(f'$\\nabla = {delta}$')
            axs[i].set_xlabel(xlabel)
            axs[i].set_ylabel(ylabel)
            axs[i].legend()
            axs[i].grid(True)

        fig.tight_layout()
        if saveTo is not None:
            plt.savefig(saveTo)
            print(f"Figure saved at {saveTo}")

    def plot_output(self, signal, delta, saveTo=None, fig_name="Figure", xlabel="t (Time)", ylabel="x(t)", yticks=[0, 0.5, 1]):
        output_signal, impulses_responses = self.output_approx(signal, delta)
        num_cols = 3
        num_plots = len(impulses_responses) + 1
        num_rows = (num_plots + num_cols - 1) // num_cols
        time_range = np.linspace(-signal.INF, signal.INF + 1, 1000)

        fig, axs = plt.subplots(num_rows, num_cols, figsize=(12, 8))
        fig.suptitle(fig_name, y=0.99)
        plt.subplots_adjust(hspace=1.5, wspace=1)
        axs = axs.flatten()
        delta_multiple = -(1 / delta) * signal.INF

        for i in range(len(impulses_responses)):
            impulse_response_values = np.vectorize(impulses_responses[i].func)(time_range)
            axs[i].plot(time_range, impulse_response_values)
            axs[i].set_title(f'$h(t - ({delta_multiple}\\nabla)) * x({delta_multiple}\\nabla) \\nabla$')
            axs[i].set_xlabel(xlabel)
            axs[i].set_ylabel(ylabel)
            axs[i].set_yticks(yticks)
            axs[i].grid(True)
            delta_multiple += 1

        last_plot = len(impulses_responses)
        output_signal_values = np.vectorize(output_signal.func)(time_range)
        axs[last_plot].plot(time_range, output_signal_values, label='Sum')
        axs[last_plot].set_title('Output = Sum')
        axs[last_plot].set_xlabel(xlabel)
        axs[last_plot].set_ylabel(ylabel)
        axs[last_plot].set_yticks(yticks)
        axs[last_plot].grid(True)
        axs[last_plot].legend()

        fig.tight_layout()
        if saveTo is not None:
            plt.savefig(saveTo)
            print(f"Figure saved at {saveTo}")

    

    def output_with_varying_delta(self, signal, delta_values, saveTo=None, fig_name="Figure", xlabel="t (Time)", ylabel="x(t)", yticks=[0, 0.5, 1]):
        num_cols = 2  
        num_plots = len(delta_values)
        num_rows = (num_plots + num_cols - 1) // num_cols
        time_range = np.linspace(-signal.INF, signal.INF + 1, 1000)
        fig, axs = plt.subplots(num_rows, num_cols, figsize=(12, 8))
        fig.suptitle(fig_name, fontsize=14)
        plt.subplots_adjust(hspace=0.5, wspace=0.4)
        axs = axs.flatten()

        for i, delta in enumerate(delta_values):
            output_signal, _ = self.output_approx(signal, delta)
            reconstructed_signal_values = np.vectorize(output_signal.func)(time_range)
            actual_signal_values = (1 - np.exp(-time_range)) * (time_range >= 0)

            axs[i].plot(time_range, reconstructed_signal_values, label=f'$y_{{approx}}(t)$')
            axs[i].plot(time_range, actual_signal_values, label='$y(t) = (1 - e^{-t})u(t)$', color='orange')
            axs[i].set_title(f'$\\nabla = {delta}$')
            axs[i].set_xlabel(xlabel)
            axs[i].set_ylabel(ylabel)
            axs[i].legend()
            axs[i].grid(True)

        fig.tight_layout()
        if saveTo is not None:
            plt.savefig(saveTo)
            print(f"Figure saved at {saveTo}")

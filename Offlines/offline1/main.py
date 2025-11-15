import numpy as np
import matplotlib.pyplot as plt

from DiscreteSignal import DiscreteSignal
from LTI_Discrete import LTI_Discrete

from ContinuousSignal import ContinuousSignal
from LTI_Continuous import LTI_Continuous
# path1 = "Offlines/offline1/discrete_fig/"
# path2 = "Offlines/offline1/continuous_fig/"
# delta = 0.5

def main():      
    
    # Stock Market Prices as a Python List
    # price_list = list(map(int, input("Stock Prices: ").split()))
    # n = int(input("Window size: "))
    # alpha = float(input("Alpha: "))

    
    price_list = [10,11,12,9,10,13,15,16,17,18]
    n = 3
    alpha = 0.8

    # print(price_list)
    # print(n)
    # print(alpha)

    count = len(price_list)+ n - 1
    input_signal = DiscreteSignal(len(price_list))
    for i in range(len(price_list)):
        input_signal.set_value_at_time(i,price_list[i])

    impulse = DiscreteSignal(len(price_list))
    for i in range(n):
        impulse.set_value_at_time(i,alpha*((1-alpha)**i))

    #print(impulse.values)
    # Determine the values after performing Exponential Smoothing
    # The length of exsm should be = len(price_list) - n + 1
    lti = LTI_Discrete(impulse)
    a, exsm =  lti.output(input_signal)
    #print(exsm.values)

    exsm = exsm.values[len(price_list) + n -1: -1]
    print("Exponential Smoothing: " + ", ".join(f"{num:.2f}" for num in exsm))
    # Output should be: 11.68, 9.47, 9.82, 12.29, 14.40, 15.62, 16.64, 17.63
    




























    #price_list = list(map(int, input("Stock Prices: ").split()))
    #n = int(input("Window size: "))

    # price_list = [1, 2, 3, 4, 5, 6, 7, 8]
    # n = 4

    # input_signal = DiscreteSignal(len(price_list))

    # for i in range(len(price_list)):
    #     input_signal.set_value_at_time(i, price_list[i])
    
    # impulse_signal_uw = DiscreteSignal(len(price_list))

    # for i in range(n):
    #     impulse_signal_uw.set_value_at_time(i, 1/n)

    # weights = np.zeros(n)
    # for i in range(n):
    #     weights[i] = (i)/((n*(n+1))/2)
    # print("wight before flipping", weights)
    # weights  = np.flip(weights)
    # print(weights)

    # impulse_signal_w = DiscreteSignal(len(price_list))

    # for i in range(n):
    #     impulse_signal_w.set_value_at_time(i, weights[i])


    # print(input_signal.values)
    # print(impulse_signal_uw.values)
    # print(impulse_signal_w.values)

    # lti_system = LTI_Discrete(impulse_signal_uw)

    # a,uma = lti_system.output(input_signal)

    # lti_system = LTI_Discrete(impulse_signal_w)
    # a,wma = lti_system.output(input_signal)

    # # Please determine uma and wma.

    # # Unweighted Moving Averages as a Python list
    # uma = uma.values[impulse_signal_uw.range + n -1: -1]

    # # Weighted Moving Averages as a Python list
    # wma = wma.values[impulse_signal_w.range + n -1: -1]

    # #  Print the two moving averages
    # print("Unweighted Moving Averages: " + ", ".join(f"{num:.2f}" for num in uma))
    # print("Weighted Moving Averages:   " + ", ".join(f"{num:.2f}" for num in wma))




    # Input for first polynomial
    # d1 = int(input("Degree of the first polynomial: "))
    # poly1 = list(map(int, input("Coefficients: ").split()))
    # d1= 3
    # poly1 = [2,0,-3,1]


    # # Input for second polynomial
    # # d2 = int(input("Degree of the second polynomial: "))
    # # poly2 = list(map(int, input("Coefficients: ").split()))
    # d2= 2
    # poly2 = [3,-2,1]
    # print("Polynomial 1: ", poly1)
    # print("Polynomial 2: ", poly2)
    # # Multiply the polynomials using Discrete-Time Convolution

    # input_signal = DiscreteSignal(INF = d1*d2)
    # response = DiscreteSignal(INF = d1*d2)

    # for i in range(len(poly1)):
    #     input_signal.set_value_at_time(i,poly1[i])

    # for i in range(len(poly2)):
    #     response.set_value_at_time(i,poly2[i])

    # lti = LTI_Discrete(response)
    # impulse = lti.linear_combination_of_impulses(input_signal)
    # print(impulse)

    # shifted_impulse_response,output = lti.output(input_signal)
    # print(output.values)

    
    
   


    # Print the result





























    # INF = 5  
    
    # # Create Discrete Input Signal
    # input_signal_discrete = DiscreteSignal(INF)
    # input_signal_discrete.set_value_at_time(0, 0.5)
    # input_signal_discrete.set_value_at_time(1, 2)
    # input_signal_discrete.plot_input_signal(
    #     path=path1,
    #     fig_name="Figure 1: Input Discrete Signal",
    #     filename="figure1.png",
    #     title="x[n]",
    #     xlabel="n (Time Index)",
    #     ylabel="x[n]"
    # )

    # # Create Discrete Impulse Response
    # impulse_response_discrete = DiscreteSignal(INF)
    # impulse_response_discrete.set_value_at_time(0, 1)
    # impulse_response_discrete.set_value_at_time(1, 1)
    # impulse_response_discrete.set_value_at_time(2, 1)
    # impulse_response_discrete.plot_input_signal(
    #     path=path1,
    #     fig_name="Impulse Response Signal",
    #     filename="figure3.png",
    #     title="h[n]",
    #     xlabel="n (Time Index)",
    #     ylabel="h[n]"
    # )

    # # Discrete LTI System
    # lti_discrete = LTI_Discrete(impulse_response=impulse_response_discrete)
    # lti_discrete.plot_impulse_responses(
    #     input_signal_discrete,
    #     path=path1,
    #     fig_name="Figure 2: Impulses Multiplied by Coefficients",
    #     main_title="Impulses Multiplied by Coefficients"
    # )
    
    # # Plot Discrete Output Response
    # lti_discrete.plot_output_signal(
    #     input_signal_discrete,
    #     path=path1,
    #     fig_name="Figure 3: Output Response of Discrete Signal",
    #     main_title="Response of Output Signal"
    # )

    # # Continuous Signals
    # INF = 3
    # input_signal_continuous = ContinuousSignal(lambda t: np.exp(-t) * (t >= 0))
    # input_signal_continuous.plot_input_signal(
    #     t_range=[-5, 5],
    #     path=path2,
    #     fig_name="Figure 5: Continuous Input Signal",
    #     title="x(t) INF=3",
    #     xlabel="t (Time)",
    #     ylabel="x(t)"
    # )

    # impulse_response_continuous = ContinuousSignal(lambda t: 1 if t >= 0 else 0)
    # impulse_response_continuous.plot_input_signal(
    #     t_range=[-5, 5],
    #     path=path2,
    #     fig_name="Figure 6: Continuous Impulse Response",
    #     filename="impulse_response.png",
    #     title="x(t)",
    #     xlabel="t (Time)",
    #     ylabel="x(t)"
    # )

    # # Continuous LTI System
    # lti_continuous = LTI_Continuous(impulse_response_continuous)
    
    # # Plot Input and Output with Different Delta Values
    # lti_continuous.plot_impulse_input(
    #     input_signal_continuous,
    #     delta,
    #     saveTo=path2 + 'figure6.png',
    #     fig_name="Figure 6: Impulses Multiplied by Coefficients for Continuous Signal",
    #     xlabel="t (Time)",
    #     ylabel="x(t)"
    # )
    
    # lti_continuous.input_with_varying_delta(
    #     input_signal_continuous,
    #     saveTo=path2 + 'figure7.png',
    #     fig_name="Figure 7: Reconstruction of Input Signal with Varying Δ",
    #     xlabel="t (Time)",
    #     ylabel="x(t)"
    # )
    
    # lti_continuous.plot_output(
    #     input_signal_continuous,
    #     delta,
    #     saveTo=path2 + 'figure8.png',
    #     fig_name="Figure 8: Output Response of Continuous Signal",
    #     xlabel="t (Time)",
    #     ylabel="x(t)"
    # )
    
    # lti_continuous.output_with_varying_delta(
    #     input_signal_continuous,
    #     [0.5, 0.1, 0.05, 0.01],
    #     saveTo=path2 + 'figure9.png',
    #     fig_name="Figure 9: Approximate Output with Varying Δ",
    #     xlabel="t (Time)",
    #     ylabel="y(t)"
    # )


if __name__ == "__main__":
    main()

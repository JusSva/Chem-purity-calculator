import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

def baseBellCurveFunctionGenerration (peakTemperature, graphSpreadValue, notedDowntemperature):
    '''
    notedDowntemperature: The temperature in K that is noted in the guidebook as "heat to this temperature". 
        During my experiments with Redline Base it was 340K. BUT, Redline's recipe only states to mix the components. Peak purity was reached at 299.5K. If there is no noted temperature, try inputting 300K *shrugs*
    peaktemperature: Is calculated from the other function. Temperature in K at which 100% purity is achieved.
    graphSpreadValue: Guesswork value. 13.6 is close enough, though the actual number should be, I guess, somewhere around 13.5-13.7.
    '''

    data = {
        'temperature': range(notedDowntemperature, notedDowntemperature + 51),
        'purity': np.exp(-((np.array(range(notedDowntemperature, notedDowntemperature + 51)) - peakTemperature) ** 2) / (2 * (graphSpreadValue ** 2)))
    }
    calculatedData = pd.DataFrame(data, index=data['temperature'])
    return calculatedData



def calculatePeakTemperature (experimentalPurity, experimentalTemp, graphSpreadValue):
    '''
    experimentalPurity: The purity of the experimental result. Value between 0 and 1. 
    experimentalTemp: The temperature in K at which the components were heated up to, before adding the final one. 


    Formula for the bell curve:
    P = a * e^{-(x-b)^2 / (2* c^2)} 
    a = 1 or a = 100, doesnt matter. It is the purity value of the peak 
    b is our peak, this is the final answer of these calculations
    c is the spread of the curve. Through guess work it is somewhere around 13.6. After finishing the math, this number is REALLY close to the actual value, but its still off.
    P is the purity of the product. Use either the value of the singular experiment or the same as a
    x is the temperature to which the solution was heated to during the experiment. When calculating 100% purity, (x-b) = 0
    so the final formula looks like:
    P = e^{-(x-b)^2 / (2* 13.6^2)}
    from that formula we express our b:
    b = +- sqrt{ln(P) * 2 * 13.6^2} + x  
    '''
    
    #-np.sqrt{ln(P)* 2*(13.6)**2} - x
    peakTemperatureOne = -np.sqrt(-np.log(experimentalPurity)* 2 *(graphSpreadValue)**2) + experimentalTemp

    #np.sqrt{ln(P)* 2*(13.6)**2} - x
    peakTemperatureTwo = np.sqrt(-np.log(experimentalPurity)* 2*(graphSpreadValue)**2) + experimentalTemp
    return peakTemperatureOne, peakTemperatureTwo



def processExperimentalData (experimentalPurity, experimentalTemp, notedDowntemperature=340, graphSpreadValue = 13.6):

    '''
    Combining the two other functions. 

    It is highly likely that one of the produced graphs will not be a normal distribution. Disregard that one. Only the normally distributed one is real.
    
    experimentalPurity: The purity of the experimental result. Value between 0 and 1. 
    experimentalTemp: The temperature in K at which the components were heated up to, before adding the final one. 
    notedDowntemperature: The temperature in K that is noted in the guidebook as "heat to this temperature". 
            During my experiments with Redline Base it was 340K. BUT, Redline's recipe only states to mix the components. Peak purity was reached at 299.5K. If there is no noted temperature, try inputting 300K *shrugs*
    graphSpreadValue: Guesswork value. 13.6 is close enough, though the actual number should be, I guess, somewhere around 13.5-13.7.
    '''
    
    peakTemperatureOne, peakTemperatureTwo = calculatePeakTemperature(experimentalPurity, experimentalTemp, graphSpreadValue)  

    calculatedDataOne = baseBellCurveFunctionGenerration (peakTemperatureOne, graphSpreadValue, notedDowntemperature)
    calculatedDataTwo = baseBellCurveFunctionGenerration (peakTemperatureTwo, graphSpreadValue, notedDowntemperature)
    calculatedDataOne.rename(columns={'purity': 'purityOne'}, inplace=True)
    calculatedDataTwo.rename(columns={'purity': 'purityTwo'}, inplace=True) 

    calculatedDataFinal = pd.concat([calculatedDataOne, calculatedDataTwo], axis=1)
    plt.plot(calculatedDataFinal['purityOne'], label='Data One', color='blue')
    plt.plot(calculatedDataFinal['purityTwo'], label='Data Two', color='orange')
    plt.text(peakTemperatureOne-10, 1.01, f'Peak One: {peakTemperatureOne:.2f}K', fontsize=10, color='blue')
    plt.text(peakTemperatureTwo, 1.01, f'Peak Two: {peakTemperatureTwo:.2f}K', fontsize=10, color='orange')
    plt.xlabel('Temperature, K')
    plt.ylabel('Purity, 0.0 - 1.0')
    plt.legend()
    plt.show()

    print('Data One', peakTemperatureOne, 'Data Two', peakTemperatureTwo)
    return peakTemperatureOne, peakTemperatureTwo


processExperimentalData(0.86, 360)
import numpy as np
import matplotlib as plt
V = float(Input("Enter source voltage (V):"))
R = float(input("Enter resistance (Ohms):"))
C = float(input(Enter capacitance(Farads):))

T = R*C
t = np.linspace(0, 5*T, 500)
V_charge = V*(1 - np.exp(-t / T))
V_discharge = V*np.exp(-t/T)

plt.plot(t, V_charge, label="charging")
plt.plot(t, v_discharge, label="Discharging")
plt.title("RC Circuit: Capacitor charging & Discharging")
plt.xlabel("Time (S)")
plt.ylabel("Voltage (V)")
plt.legend()
plt.grid(True)
plt.show()
         
              
            
          

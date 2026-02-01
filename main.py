import matplotlib.pyplot as plt
import numpy as np
import math

#Constants
c = 3 * 10 ** 8
t = float(input("Enter time constant (s): "))
x = float(input("Enter position constant (m): "))

#gets input (for A, f, and phi) for Signal 1
print("SIGNAL 1:")
Amplitude1 = float(input("Enter Amplitude (V): "))
Frequency1 = float(input("Enter Frequency (Hz): "))
Iphase1 = float(input("Enter Initial Phase (radians): "))

#Makes Calculations(for lamda, omega, and k) from inputs for Signal 2
Wavelength1 = c / Frequency1
AngF1 = 2 * math.pi * Frequency1
WaveNum1 = 2 * math.pi / Wavelength1

#gets input (for A, f, and phi) for Signal 2
print("SIGNAL 2:")
Amplitude2 = float(input("Enter Amplitude (V): "))
Frequency2 = float(input("Enter Frequency (Hz): "))
Iphase2 = float(input("Enter Initial Phase (radians): "))

#Makes Calculations(for lamda, omega, and k) from inputs for Signal 2
Wavelength2 = c / Frequency2
AngF2 = 2 * math.pi * Frequency2
WaveNum2 = 2 * math.pi / Wavelength2

#Finds max period for Time and Position graphs
periodpos = max(Wavelength1, Wavelength2)
periodtime = max(1/Frequency1, 1/Frequency2)

#Sets range of variables as directly proportional to period
X = np.arange(0, 3 * periodpos, 0.03 * periodpos)
T = np.arange(0, 3 * periodtime, 0.03 * periodtime)

#Applies formula with respect to Time or Position for both signals
Signal1pos = Amplitude1 * np.sin((WaveNum1 * X)-(AngF1 * t) + Iphase1)
Signal2pos = Amplitude2 * np.sin((WaveNum2 * X)-(AngF2 * t) + Iphase2)
Signal1time = Amplitude1 * np.sin((WaveNum1 * x)-(AngF1 * T) + Iphase1)
Signal2time = Amplitude2 * np.sin((WaveNum2 * x)-(AngF2 * T) + Iphase2)

#Shows 2 graphs at once
fig, ax = plt.subplots(1,2, figsize=(10,5))

#Plot functions in relation to time
ax[0].plot(X, Signal1pos, 'r-')
ax[0].plot(X, Signal2pos, 'b-')
ax[0].plot(X, (Signal1pos+Signal2pos), 'm--')

#labels
ax[0].set_xlabel("Position (m)")
ax[0].set_ylabel("Voltage (V)")
ax[0].set_title("Voltage vs Position")

#legend and grid
ax[0].grid(True)
ax[0].legend(["Signal 1", "Signal 2", "Interference"])

#Plot functions in relation to time
ax[1].plot(T, Signal1time, 'y-')
ax[1].plot(T, Signal2time, 'c-')
ax[1].plot(T, (Signal1time+Signal2time), 'g--')

#labels
ax[1].set_xlabel("Time (s)")
ax[1].set_ylabel("Voltage (V)")
ax[1].set_title("Voltage vs Time")

#legend and grid
ax[1].grid(True)
ax[1].legend(["Signal 1", "Signal 2", "Interference"])
plt.show()
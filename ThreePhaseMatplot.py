import matplotlib.pyplot as plt
import numpy as np

time = np.arange(0.,2.,.01)
r = 1 + np.sin(2*np.pi*time)
s = 1 + np.sin(2*np.pi*time + 120*np.pi/180)
t = 1 + np.sin(2*np.pi*time + 240*np.pi/180)

plt.plot(time,r)
plt.plot(time,s)
plt.plot(time,t)

plt.xlabel('time (s)')
plt.ylabel('voltage (mV)')
plt.title('Three Phase Signal Diagram')
plt.grid(True)
plt.savefig("ThreePhaseSignal.png")
plt.show()
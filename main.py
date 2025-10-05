import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

print('Environment ready!')

df = pd.DataFrame(np.random.rand(5, 3), columns=['A', 'B', 'C'])
print(df.head())

df.plot(title='Random Data', style='o-')
plt.xlabel('Index')
plt.ylabel('Value')
plt.tight_layout()
plt.savefig('plot.png')
print("Plot saved to plot.png")

import matplotlib.pyplot as plt
import numpy as np
sectors = np.array(['Tech','Energy','HealthCare','Finance','Retail','Media','Agriculture','Real Estate','Construction','Hospitality','Transportation','Media',
                    'Entertainment',
    'Pharmaceuticals',
    'Aerospace',])
Returns = np.array([
    12.5, 8.3, 10.2, 5.6, 7.9,
    9.4, 6.8, 11.3, 7.2, 8.9,
    10.5, 6.4, 13.2, 9.7, 14.1
])
fig, ax = plt.subplots(figsize=(14, 7), facecolor='khaki')
plt.xticks(rotation=45, ha='right')
ax.set_facecolor('khaki')
ax.bar(sectors,Returns,color ='indigo',label = 'Returns')
plt.title('Different Sectors in India And Stock Values',fontsize = '14',fontweight ='bold')
plt.xlabel('sectors')
plt.ylabel('Returns')
plt.legend()
plt.show()
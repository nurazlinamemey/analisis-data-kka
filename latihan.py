import pandas as pd 
import matplotlib.pyplot as plt
import seaborn as sns

data = pd.read_csv('nilai_siswa.csv')
print(data.info())
print(data.head())
print(data.describe())

print("Rata Rata:", data['nilai'].mean())
print("Median:", data['Nilai'].median())
print("Modus:", data['Nilai'].mode()[0])

matematika = data[data['Matpel'] == 'Matematika']
print("rata-rata matematika:", matematika['Nilai'].mean())
print("median matematika:", matematika['Nilai'].median())
print("modus matematika:", matematika['Nilai'].mode()[0])
print(matematika)

bahasaindonesia = data[data['Matpel'] == 'Bahasa Indonesia']
print("rata-rata bahasa indonesia:", bahasaindonesia['Nilai'].mean())
print("median bahasa indonesia:", bahasaindonesia['Nilai'].median())
print("modus bahasa indonesia:", bahasaindonesia['Nilai'].mode()[0])
print(bahasaindonesia)

bahasainggris = data[data['Matpel'] == 'Bahasa Inggris']
print("rata-rata bahasa inggris:", bahasainggris['Nilai'].mean())
print("median bahasa inggris:", bahasainggris['Nilai'].median())
print("modus bahasa inggris:", bahasainggris['Nilai'].mode()[0])
print(bahasainggris)

produktif = data[data['Matpel'] == 'Produktif']
print("rata-rata produktif:", produktif['Nilai'].mean())
print("median produktif:", produktif['Nilai'].median())
print("modus produktif:", produktif['Nilai'].mode()[0])
print(produktif)

fisika = data[data['Matpel'] == 'Fisika']
print("rata-rata fisika:", fisika['Nilai'].mean())
print("median fisika:", fisika['Nilai'].median())
print("modus fisika:", fisika['Nilai'].mode()[0])
print(fisika)

data.groupby('Matpel')['Nilai'].agg(['max','min'])
rata = data.groupby('Matpel')['Nilai'].mean()
rata.plot(kind='bar')
plt.title('Rata-Rata Nilai per Matpel')
plt.xlabel('Mata Pelajaran')
plt.ylabel('Nilai Rata-Rata')
plt.tight_layout()
plt.show()

sns.boxplot(x='Matpel', y='Nilai', data=data)
plt.title('Sebaran Nilai per Mata Pelajaran')
plt.tight_layout()
plt.show()  
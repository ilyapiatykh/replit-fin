from sympy import symbols

k, T, C, L = symbols('k T C L')
#1 способ
C_ost=70000
Am_lst=[]
C_ost_lst=[]

#что такое фор?
# оператор цикла в питоне
# спасибо! 5
for i in range(8):
  Am = (C-L)/T
  C_ost -= Am.subs({C:70000, T:8, L:0})
  Am_lst.append(round(Am.subs({C:70000, T:8, L:0}),2))
  C_ost_lst.append(round(C_ost,2))
    
print('Am_lst =', Am_lst)
print('C_ost_lst =', C_ost_lst)
# корректные изменения

Aj = 0
C_ost = 70000
Am_lst_2 = []
C_ost_lst_2 = []

for i in range(5):
    Am = k * 1/T * (C - Aj)
    C_ost -= Am.subs({C: 70000, T: 8, k: 2})
    Am_lst_2.append(round(Am.subs({C: 70000, T: 8, k: 2}), 2))
    Aj += Am
    C_ost_lst_2.append(round(C_ost, 2))

print('Am_lst_2:', Am_lst_2)
print('C_ost_lst_2:', C_ost_lst_2)

#Контейнер табличного вывода
import pandas as pd

#что такое pandas?
# билиотека для работы с табличными данными
# 5!

Y = range(1, 9)

table1 = list(zip(Y, C_ost_lst, Am_lst))
table2 = list(zip(Y, C_ost_lst_2, Am_lst_2))

tfame = pd.DataFrame(table1, columns= ['Y', 'C_ost_lst', 'Am_lst'])
tfame2 = pd.DataFrame(table2, columns= ['Y', 'C_ost_lst_2', 'Am_lst_2'])

print(tfame)
print(tfame2)

#Контейнер визуализации
from matplotlib import pyplot as plt

# что такое matplotlib?
# библиотека для визуализации данных
# спасибо! 5

# plt.plot(tfame['Y'], tfame['C_ost_lst'], label = 'Am')
# plt.plot(tfame2['Y'], tfame2['C_ost_lst_2'], label = 'Am_2')

# plt.show()

# vals = Am_lst_2
# labels = list(range(1, 6))
# explode = (0.1, 0.1, 0.1, 0.1, 0.1)
# fig, ax = plt.subplots()
# ax.pie(vals,
#        labels=labels,
#        explode=explode,
#        autopct='%1.1f%%',
#        shadow=True,
#        wedgeprops={
#            'lw': 1,
#            'ls': '--',
#            'edgecolor': 'k'
#        },
#        rotatelabels=True)
# ax.axis('equal')
# plt.show()

# 3 вариант
import os

print(os.getenv("SECRET1"))
print(os.getenv("SECRET2"))
print(os.getenv("SECRET3"))
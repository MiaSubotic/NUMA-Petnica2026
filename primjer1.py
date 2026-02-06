import matplotlib.pyplot as plt

x=[1, 2, 3, 4, 5]
y1=[1, 4, 9, 16, 25]
y2=[1, 8, 27, 64, 125]
y3=[1, 16, 81, 256, 625]
plt.plot(x, y1, label='y1', color='red')
plt.plot(x, y2, label='y2', color='blue')
plt.plot(x, y3, label='y3', color='green')
#plt.plot(x, y, linestyle = 'none', marker = 'o') tackice

#plt.hist(x, y, edgecolor = 'black') histogram
plt.show()







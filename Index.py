import matplotlib.pyplot as plt

X = [0, 3, 6, 9, 12, 15, 18, 21, 24, 27, 30]
Y_1 = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 1]
Y_2 = [0, 12, 23, 29, 11, 20, 30, 26, 21, 23, 1]

plt.plot(X, Y_1, linestyle ='dotted', marker ='D')
plt.plot(X, Y_2, linestyle='dotted', marker = 'D')
plt.title('VELOCITY - TIME - GRAPH')
plt.xlabel('VELOCITY M/S')
plt.ylabel('TIME(PER SECOND)')
plt.xlim(3,30)
plt.ylim(3,30)
plt.legend()
plt.show()
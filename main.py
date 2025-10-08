import numpy as np
import math
import matplotlib.pyplot as plt

def load_csv_to_array(file_name):
    data_array = np.loadtxt(file_name, delimiter=',')
    return data_array

def plot_data(data, k=-0.5, m=0.1425):
    arr = np.asarray(data)
    if arr.ndim == 1:
        arr = arr.reshape(-1, arr.shape[0])
    if arr.shape[1] >= 2:
        x = arr[:,0]
        y = arr[:,1]
    else:
        raise ValueError("Data måste ha minst två kolumner (x,y).")

    labels = arr[:,2] if arr.shape[1] >= 3 else None

    plt.figure(figsize=(7,5))
    if labels is None:
        plt.scatter(x, y, s=20, alpha=0.7)
    else:
        plt.scatter(x, y, c=labels, cmap='bwr', s=20, alpha=0.8, edgecolors='k', linewidths=0.2)

    xs = np.linspace(np.min(x), np.max(x), 200)
    ys = k * xs + m
    plt.plot(xs, ys, color='green', linewidth=2, label=f'y = {k}x + {m}')
    plt.xlabel('x')
    plt.ylabel('y')
    plt.title('Data med linjen y = kx + m')
    plt.legend()
    plt.grid(True)
    plt.tight_layout()
    plt.show()


def calculate_point_position(x, y):
    k = -0.5
    m = 0.1425
    line_y = k * x + m
    if y > line_y:
        return 1
    elif y < line_y:
        return 0

def main():
    data_array = load_csv_to_array('unlabelled_data.csv')
    return_array = []

    for point in data_array:
        x, y = point
        position = calculate_point_position(x, y)
        return_array.append((x,y,position))
    
    np.savetxt('labelled_data.csv', return_array, delimiter=',', fmt='%.6f,%.6f,%d')
    plot_data(return_array)

if __name__ == "__main__":
    main()
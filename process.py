import numpy as np

data = np.loadtxt("students.csv",delimiter=",")

def basic_info():
    print("____Basic Information Center____\n")
    print(f"The dataset shape is {data.shape}\n")
    print(f"The dataset dimensions are {data.ndim}\n")
    print(f"The dataset shape itemsize is {data.itemsize}\n")
    print(f"The dataset shape size is {data.size}\n")
    print(f"The dataset shape bytes are {data.nbytes}\n")

def statistics():
    print("____ Statistics Center____\n")
    print(f"The Maximum in dataset is {np.max(data)}\n")
    print(f"The Minimum in dataset is {np.min(data)}\n")
    print(f"The Mean of dataset is {np.mean(data)}\n")
    print(f"The Median of dataset is {np.median(data)}\n")
    print(f"The Standard Deviation of dataset is {np.std(data)}\n")

def filtering(user):
    print(f"Here is the masked dataset {data[data>user]}\n")

def slicing():
    
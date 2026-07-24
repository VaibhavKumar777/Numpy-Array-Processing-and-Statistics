import numpy as np
data = np.array([])
def load_data(text):
    global data
    data = np.loadtxt(text,delimiter=",")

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

def slicing(user):
    print("____Welcome to Slicing____\n")
    if user==1:
        try:
            row = int(input("Enter the row you need: "))
            print(f"Here is the sliced dataset {data[row]}\n")
        except ValueError:
            print("Please enter Integer only\n")
    elif user==2:
        try:
            col = int(input("Enter the column you need: "))
            print(f"Here is the sliced dataset {data[:,col]}\n")
        except ValueError:
            print("Please enter Integer only\n")
    elif user==3:
            try:
                row1 = int(input("Enter the starting range you need: "))
                row2 = int(input("Enter the ending index of range you need: "))
                print(f"Here is the sliced dataset {data[row1:row2]}\n")
            except ValueError:
                print("Please enter Integer only\n")
    elif user==4:
            try:
                col1 = int(input("Enter the starting range you need: "))
                col2 = int(input("Enter the ending index you need: "))
                print(f"Here is the sliced dataset {data[:,col1:col2]}\n")
            except ValueError:
                print("Please enter Integer only\n")
    elif user==5:
         return
    else:
         print("Please only type a number between 1-5\n")

def transform(user):
     print("____Welcome to Transformation____\n")
     if user==1:
                 print(f"Here is the Transposed dataset {data.T}\n")
     elif user==2:
             try:
                nrow = int(input("Please enter the reshaped row index: "))
                ncol = int(input("Please enter the reshaped col index: "))
                print(f"Here is the Reshaped dataset {data.reshape((nrow,ncol))}\n")
             except ValueError:
                print("Please enter Integer Value only\n")
     elif user==3:
            print(f"Here is the flatten dataset {data.flatten()}\n")
     elif user==4:
              return
     else:
              print("Please only type a number between 1-4\n")
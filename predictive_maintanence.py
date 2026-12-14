import os
import scipy

folder = os.path.join(os.path.dirname(scipy.__file__), "sparse")

print(os.listdir(folder))
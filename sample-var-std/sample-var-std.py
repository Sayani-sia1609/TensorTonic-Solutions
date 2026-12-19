import numpy as np
import math

def sample_var_std(x: list) -> dict:

    n=len(x)
    arr=np.array(x)
    x_mean=np.mean(arr)
    sum=0
    for i in arr:
        sum+=(i-x_mean)**2

    var=sum/(n-1)
    std=math.sqrt(var)
    ans={"variance":var,"standard_deviation":std}
    return ans
    
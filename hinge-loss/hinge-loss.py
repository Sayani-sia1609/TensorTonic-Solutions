import numpy as np

def hinge_loss(y_true: list, y_score: list, margin: float = 1.0, reduction: str = "mean") -> float:
    l=[]
    
    for y,s in zip(y_true,y_score):
        z=y*s
        l.append(max(0,margin-z))
       
    if(reduction=="mean"):
        return np.mean(l)
    else:
        return sum(l)
from src.model import NBodyAttention
a = NBodyAttention()
print('Gravity force:', a.compute_force(1.0, 5.0, 2.0))
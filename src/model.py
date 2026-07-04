import numpy as np
class NBodyAttention:
    def compute_force(self, mass1, mass2, dist):
        return float((mass1 * mass2) / (dist**2 + 0.1))
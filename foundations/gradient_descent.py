class Solution:
    def get_minimizer(self, iterations: int, learning_rate: float, init: int) -> float:
        # Objective function: f(x) = x^2
        # Derivative:         f'(x) = 2x
        # Update rule:        x = x - learning_rate * f'(x)
        # Round final answer to 5 decimal places
        init_new = init
        for _ in range(iterations):
            init_new = init_new - learning_rate * 2 * init_new
        return round(init_new,5)




            

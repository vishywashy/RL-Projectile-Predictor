# What is the purpose of this project
Firstly, I have built a vpython simulation for my projectile using the formula:
```math
s = ut \(+ \frac{1}{2}at^2\)
```
Where this runs for both the x component and the y component creating the projectile action.

- However, that only represents one part of the project.
- My plan is to use GRPO training module on hugging face to create a model file where I will run that in ollama via langchain.
- This new model created will have a reward function using reinforcement learning to predict the angle and the velocity at which the projectile is shot when the user passes a specific range of motion.


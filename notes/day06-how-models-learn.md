1. What is a loss function?
A loss function happens during the training phase of a model, whenever a model misses a prediction, a loss function will measure how far off the model was from the right answer to allow the model to adjust its internal parameters or weight.
2. Why does a model need backpropagation?
Backpropagation is needed during weight adjustment to find out which parameter was the most responsible of the error which will need more adjustment as compared to the one that was less responsible of the error which will need minimal adjustment.

3. Explain gradient descent.

Backpropagation and gradient descent are partners, but they are not the same thing.
Think of it like this:
Backpropagation
Answers:
"Which weights should change, and by how much?"
It computes the gradients.

Gradient Descent
Answers:
"Now that I know the gradients, how should I move the weights to reduce the loss?"
It performs the update step.
An analogy:
Imagine you're coaching a basketball player.
Backpropagation is like reviewing game footage to identify which mistakes contributed most to the loss.
Gradient Descent is the practice session where the player adjusts their technique based on that feedback.
One analyzes.
The other improves.

4. Training vs. Inference
Training is the process of teaching the model by updating its weights using data. Inference is the process of using the trained model to make predictions without changing its weights.

5. Epochs and Batches
Batch: A subset of the training data processed in one iteration.
Epoch: One complete pass through the entire training dataset.
Example:
Suppose you have:
10,000 banking transactions.
Batch size:
1,000.
Then:
10 batches = 1 epoch.
If you train for 20 epochs:
The model sees the full dataset 20 times.

6. Why are GPUs valuable?
GPUs are valuable during training because they can perform thousands of mathematical operations in parallel, allowing batches of training examples to be processed much faster than on a CPU.


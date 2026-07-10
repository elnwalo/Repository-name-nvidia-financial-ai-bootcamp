HOW Attention Works.

Imagine You're Reading This Sentence
The customer disputed the payment because the transaction looked fraudulent.
Question:
When AI reaches:
fraudulent
Should it pay attention to:
The
or
transaction
Obviously:
transaction.
But...
How does AI decide?
The answer is:
Mathematics.

The Dot Product
This is one of the most important operations in AI.
Suppose we have two vectors.
Customer

↓

[2
1
4]
Transaction
↓
[3
2
5]
The dot product simply multiplies matching positions and adds them.
Example:
(2×3)+(1×2)+(4×5)

=

6+2+20

=

28
Large number:
Very similar.
Small number:
Not very similar.
Negative:
Very different.

Why Is This Amazing?
Attention asks:
How similar is my Query to every Key?
Similarity is measured using...
The dot product.

Example
Suppose:
Query:
Fraud
Compare it to Keys:
Transaction

↓

92
Customer
↓
15
Coffee
↓
2
Bank
↓
31
Chargeback
↓
85
Merchant
↓
40
Now attention knows:
Focus mostly on:
Transaction
Chargeback
Ignore:
Coffee

Scaling
One problem.
Imagine vectors have:
4096 dimensions.
Dot products become huge.
Example:
7284

9183

6501
Those enormous numbers make learning unstable.
So Transformers divide by:
√d
Where:
d = embedding dimension.
This keeps numbers manageable.
This is called:
Scaled Dot Product Attention.

Softmax
Now we have scores.
Example:
92

85

40

15

2
Softmax converts them into probabilities.
Instead:
92

↓

0.48
85
↓
0.41
40
↓
0.08
15
↓
0.02
2
↓
0.01
Now:
Everything sums to:
1.0
Attention now says:
Spend:
48%
of my attention here.
41%
here.
Almost nothing
there.

The Attention Equation
Don't memorize it.
Just appreciate it.
Let's interpret it.
First:
Compare Query against every Key.
↓
Dot Product
↓
Scale
↓
Softmax
↓
Multiply by Values
↓
New embedding.
That's it.
The famous attention equation.

1. Why do we use the dot product in attention?
The dot product measures the similarity between a Query vector and each Key vector. Higher similarity scores indicate that the model should pay more attention to those tokens.

2. Why do we divide by √d?
As the embedding dimension increases, the expected magnitude of the dot product also increases.
Example:
Imagine comparing:
3-dimensional vectors
vs
4096-dimensional vectors.
The second naturally produces much larger dot products.
Dividing by √d (d is the embedding  dimension)
keeps those values in a range where Softmax behaves well.
This prevents training instability.

3. What does Softmax accomplish?
Softmax converts the attention scores into a probability distribution, allowing the model to assign different attention weights to each token while ensuring the weights sum to one.

4. Explain the Attention Equation
Actually the order is:
Dot Product
Divide by √d
Softmax
Multiply Values
So I'd say:
The attention equation compares the Query with every Key using the dot product, scales the scores by dividing by √d to keep them numerically stable, converts those scores into probabilities using Softmax, and finally uses those probabilities to combine the Value vectors into a new contextual representation.
5. Why is Attention Better?
Because it helps the model focus on what matters the most.

6. Why do GPUs accelerate Attention?
GPUs accelerate attention because the attention mechanism is dominated by large matrix multiplications, which GPUs execute extremely efficiently using thousands of parallel processing cores.


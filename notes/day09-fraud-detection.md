1. Why are rule-based fraud systems limited?
Rule-based systems rely on static, human-written "if/then" statements. They are easy for sophisticated fraudsters to figure out and bypass, they create mountains of conflicting rules that are nightmare to maintain, and they completely fail to catch complex, multi-layered fraud patterns that humans haven't explicitly coded yet.
Rules don't generalize. They only catch fraud that someone has already anticipated.
Machine learning can discover patterns that humans never explicitly wrote down.


2. Why is fraud detection considered a classification problem?
In machine learning, classification is about assigning each transaction to one of two classes. For fraud detection, the goal is to label a live transaction into one of two distinct categories: Legitimate (Class 0) or Fraudulent (Class 1) based on its underlying features.
3. What is feature engineering?
It is the process of using domain knowledge to transform raw, messy data into clean, highly informative signals that a machine learning model can actually understand. In banking, this means taking a raw timestamp and card swipe location and calculating complex indicators, like "How many distinct zip codes has this card touched in the last 30 minutes?"

Suppose the bank gives you this:
Amount
$500

That's useful.
But suppose you create:
Transaction Amount

/

Average Spending
Now:
Normally:
$40
Today:
$500
Suddenly...
The AI sees something much more suspicious.
You created a better feature.
Another example.
Raw data:
Transaction Time

2:17 AM
Engineered feature:
Night Transaction = Yes
Another.
Raw:
15 purchases
Engineered:
15 purchases

within

4 minutes
Much more informative.
Interview answer
Feature engineering is the process of creating or transforming variables from raw data into more meaningful inputs that help machine learning models make better predictions.

4. Why is XGBoost so popular in banking?
Elite Performance on Structure/Tabular Data: It handles structured data (spreadsheets, logs) better than almost any neural network.
Handles Real-World Mess: It natively processes missing data and outliers without crashing.
Speed: It executes incredibly fast, allowing banks to make a prediction within milliseconds.
5. Why is accuracy a poor metric for fraud detection?
If 99.9% of your bank transactions are legitimate and only 0.1% are fraud, a broken model that mindlessly guesses "Legitimate" every single time will be 99.9% accurate. However, it catches exactly zero fraud and leaves the bank completely exposed. Accuracy hides catastrophic failures in heavily skewed datasets.

6. Explain Precision vs. Recall
Precision (Quality): Out of all transactions the AI flagged as fraud, how many were actually fraud? High precision means fewer false alarms (annoyed customers getting their cards falsely declined).
Recall (Quantity): Out of all the actual fraud happening in the system, how many did the AI successfully catch? High recall means you caught almost all the bad guys, but you likely caused more false alarms to do it.
Precision protects:
Customers.
Recall protects:
The bank.

7. What is class imbalance?
Class imbalance happens when one category completely dominates your dataset. In fraud detection, legitimate transactions outnumber fraudulent ones by 10,000 to 1. This severely tricks standard AI models into ignoring the rare fraud cases entirely to take the easy path of optimizing for overall accuracy.

8. Why might a bank combine AI with human reviewers?
AI acts as a massive, ultra-fast automated net that instantly approves 99% of obvious transactions and blocks obvious fraud. However, borderline, highly complex cases are routed to a human queue. Humans possess context-aware intuition and can investigate external clues that the AI’s features cannot capture, striking the perfect balance between scale and precision.
Sometimes:
Humans review cases.
Their decisions become:
New training data.
The AI gets smarter

9. How do NVIDIA GPUs help modern fraud detection?
Fraud detection requires feature engineering and scoring over millions of concurrent streams within a strict sub-50 millisecond window. NVIDIA GPUs use parallel computing to accelerate data preparation via RAPIDS and speed up tree execution using XGBoost (tree_method='hist'). This turns massive CPU server bottlenecks into highly efficient, low-latency, real-time scoring pipelines.
Feature engineering itself is often performed by data engineering pipelines and feature stores, not necessarily by GPUs.
GPUs primarily accelerate:
Model training
Large-scale inference
Data processing libraries like RAPIDS
Deep learning
Parallel computation


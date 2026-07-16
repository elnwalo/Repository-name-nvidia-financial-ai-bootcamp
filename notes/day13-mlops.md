1. What is MLOps?
MLOps (Machine Learning Operations) is the practice of combining machine learning, software engineering, and DevOps principles to automate, deploy, monitor, and govern ML models in production reliably and efficiently. It ensures models transition smoothly from a data scientist’s experimental notebook into a stable, scalable, and audit-ready enterprise system.
MLOps applies software engineering and DevOps principles to the entire machine learning lifecycle, including data pipelines, feature engineering, model training, deployment, monitoring, governance, and retraining.
2. Why isn't training the end of the AI lifecycle?
Training is only about 10% of the journey. Once a model is trained, it must be integrated into production pipelines, serve predictions at scale, and maintain accuracy over time. In the real world, data is dynamic—consumer behaviors shift, economic conditions change, and models naturally degrade. Without a continuous loop of serving, monitoring, and automated retraining, a production model quickly becomes obsolete.
3. What is a Model Registry?
A Model Registry is a centralized repository and version-control system for trained machine learning models. It tracks a model's entire lineage: who trained it, what code and data were used, its evaluation metrics, its current deployment state (e.g., Staging vs. Production), and its historical metadata. This acts as the single source of truth for all deployed models.
4. What is a Feature Store?
A Feature Store is a central repository that stores, curates, and serves standardized data features for machine learning models. It solves a critical engineering problem: ensuring that the exact same data math (features) used to train a model offline is served with sub-millisecond consistency during real-time inference online.
5. Explain Canary Deployment.
A Canary Deployment is a roll-out strategy where a new model version is released to a tiny fraction of live production traffic (e.g., 5%) while the older, proven version handles the remaining 95%. Engineers monitor the 5% "canary" group for errors or performance anomalies. If it performs successfully, the traffic is gradually dialed up to 100%; if it fails, it is rolled back instantly with minimal customer impact.
6. Explain Shadow Deployment.
In a Shadow Deployment, the new model runs in production alongside the active model and receives 100% of the live transaction traffic—but its predictions are never sent to the end user. Instead, they are logged silently in the background. This allows engineers to stress-test the new model's performance, latency, and accuracy under real-world conditions with absolutely zero risk of a bad model output affecting customers.
7. What is Model Drift?
Model Drift (or Concept Drift) is the degradation of a model's predictive power because the statistical relationship between the inputs and the target prediction has changed. For example, a credit card fraud model might experience drift if fraudsters suddenly invent a completely new, highly complex method of money laundering that the model's static training data has never seen.
Some people distinguish:
Concept Drift → the relationship between inputs and outputs changes.
Model Drift → broader term describing declining model performance over time.
In many conversations they're used interchangeably, but knowing the distinction is useful.
8. What is Data Drift?
Data Drift occurs when the statistical distribution of the incoming input data shifts over time, even if the underlying relationship to the target remains the same. For example, if a bank launches an aggressive marketing campaign targeting Gen-Z customers, the average age and income of incoming applicants will shift downward compared to the historical demographic data the model was trained on.
9. Why is governance especially important in banking?
Banks operate in heavily regulated environments subject to strict mandates like the EU AI Act, Basel committee standards, and strict internal risk controls. AI models making loan approvals, credit scoring, or transaction-monitoring decisions cannot be black boxes. Banks must have robust MLOps governance to guarantee explainability (why a model made a decision), fairness/bias mitigation, and a 100% auditable trail of a model's lifecycle to present to regulatory examiners.


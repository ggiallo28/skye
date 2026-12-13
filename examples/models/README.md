# models

What you learn: model utilities. Read in this order:

1. `cohere.py`: Cohere embeddings through `skye.provider("cohere")` (Live)
2. `cost_tracking.py`: Estimating request cost with CostCalculator (Live)
3. `decision_model.py`: The DecisionModel Port (proposed-interface, guarded)
4. `retry_and_errors.py`: Provider errors and the client's own retries (Live)
5. `token_counting.py`: Counting tokens with TokenCounter (Live)

Planned, not runnable yet: these five show the interface of decision D121 (a model named by its size, the catalog of what each
model accepts, one client per provider). They fail until it is built; read them to say what you think of the interface.

6. `model_sizes.py`: Name a model by its size, not by its id
7. `catalog_dates.py`: Which model a size means, and when it changes
8. `fitted_parameters.py`: The same parameters on every model
9. `emulated_features.py`: What a model cannot do is emulated, not refused
10. `providers_together.py`: One client for the language, the embedding and the decision model

Run: `python examples/models/cohere.py`

What you see: printed results; with no key a scripted client answers and the example prints which mode ran.

What you need: `pip install skyeai`; a provider key only to call a real service.

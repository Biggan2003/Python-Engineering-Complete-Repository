# 🐍 Python Engineering — 19. Revision: Python for AI & Machine Learning

> **Purpose:** Quick but concept-rich revision of NumPy, pandas, visualization, and scikit-learn.
>
> Read this file after completing `19_AI_ML_Python.md`.
>
> **Rule:** Understand the concept first, then scan the code.

---

# 🧭 Complete Mental Map

```text
Python for AI & ML
│
├── NumPy
│   ├── Shapes
│   ├── Masks
│   ├── Broadcasting
│   ├── Axis
│   └── Linear Algebra
│
├── pandas
│   ├── loc / iloc
│   ├── Cleaning
│   ├── groupby
│   └── merge
│
├── Matplotlib
└── scikit-learn
    ├── Split
    ├── Preprocessing
    ├── Training
    ├── Evaluation
    ├── Pipelines
    └── Serialization
```

---

# 🔢 01. NumPy Essentials

```python
import numpy as np

a = np.arange(6).reshape(2, 3)

print(a.shape)             # (2, 3)
print(a[:, 1])             # [1 4]
print(a[a > 2])            # [3 4 5]
print(a.sum(axis=0))       # [3 5 7]
print(a.sum(axis=1))       # [ 3 12]
```

```text
Slice        → view (shared memory)
Mask         → copy
& and |      → with parentheses, not and / or
axis=0       → over rows, one result per column
*            → element by element
@            → matrix multiplication (n, m) @ (m, k) → (n, k)
```

---

# 📡 02. Broadcasting

Compare shapes from the right: equal, or one of them is 1.

```text
(2, 3) + (3,)   ✅
(2, 3) + (2, 1) ✅
(2, 3) + (2,)   ❌
(3, 1) - (3,)   ⚠️ gives (3, 3)
```

---

# 🐼 03. pandas Essentials

```python
import pandas as pd

data = pd.DataFrame({"city": ["A", "B", "A"], "x": [1, None, 3]})

print(data["x"].isna().sum())                            # 1
print(data.loc[data["city"] == "A", "x"].tolist())       # [1.0, 3.0]
print(data.groupby("city")["x"].sum().to_dict())         # {'A': 4.0, 'B': 0.0}
```

```text
.loc    → labels, end included
.iloc   → positions, end excluded
Change  → data.loc[condition, "column"] = value
agg     → one row per group
transform → one value per original row
merge   → like a SQL join; check the row count
```

---

# 📈 04. Charts

| Question | Chart |
|---|---|
| Change over time | Line |
| Compare categories | Bar |
| Distribution | Histogram |
| Relation | Scatter |

Use `fig, ax = plt.subplots()`, and always add a title, labels, and units.

---

# 🧠 05. Machine Learning Vocabulary

```text
X → features      y → target
Regression        → predict a number
Classification    → predict a class
Parameter         → learned
Hyperparameter    → chosen by you
```

---

# ✂️ 06. Split and Leakage

```text
1. Split
2. fit on the training data only
3. transform training and test data
4. Test set: once, at the end
```

Leakage = the model sees information it will not have in real use.

---

# 🏭 07. Pipeline Template

```python
from sklearn.datasets import load_iris
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import cross_val_score, train_test_split
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler

X, y = load_iris(return_X_y=True)
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, stratify=y, random_state=0
)

model = make_pipeline(StandardScaler(), LogisticRegression())

print(cross_val_score(model, X_train, y_train, cv=5).mean() > 0.9)  # True
print(model.fit(X_train, y_train).score(X_test, y_test) > 0.9)      # True
```

---

# 🧪 08. Preprocessing

| Problem | Tool |
|---|---|
| Scale | `StandardScaler` |
| Category | `OneHotEncoder(handle_unknown="ignore")` |
| Missing | `SimpleImputer` |
| Different columns | `ColumnTransformer` |

Trees and forests do not need scaling; linear models, KNN, SVM, and neural networks do.

---

# 📏 09. Metrics

```text
Precision = TP / (TP + FP)   → are the alarms correct?
Recall    = TP / (TP + FN)   → were the cases found?
F1        → balance of both
MAE       → average error
RMSE      → punishes large errors
R²        → 1 perfect, 0 like the mean
```

Accuracy is misleading for unbalanced classes. Always compare with a baseline.

---

# 🎭 10. Overfitting

| Training | Test | Diagnosis |
|---|---|---|
| Low | Low | Underfitting |
| High | High | Good |
| High | Low | Overfitting |

Remedies: more data, simpler model, regularization, early stopping.

---

# 💾 11. Saving a Model

```text
joblib.dump(pipeline, "model.joblib")
joblib.load("model.joblib")

Save preprocessing + model together
Use the same library version
Never load files from untrusted sources
```

---

# 🔁 12. Neural Network Training Loop

```text
1. prediction = model(X)
2. loss = loss_function(prediction, y)
3. optimizer.zero_grad()
4. loss.backward()
5. optimizer.step()
```

---

# 🚫 13. Common Mistakes

```text
❌ Preprocessing before the split
❌ fit_transform on the test data
❌ Only accuracy
❌ No baseline
❌ Tuning on the test set
❌ Random split for time series
❌ Model saved without preprocessing
```

---

# 🎤 14. Interview Quick Fire

```text
Q: fit or transform?
A: Learn, or apply what was learned.

Q: What is leakage?
A: Training with information from the test set or the future.

Q: Precision or recall for cancer screening?
A: Recall: missed cases are worse.

Q: Why cross-validation?
A: A more reliable estimate than one split.

Q: Why a pipeline?
A: No leakage, and one object to deploy.
```

---

# 🧪 15. Final Self-Test

```text
1. Predict the shape of (4, 1) + (3,).

2. Explain view and copy.

3. Standardize the columns of a matrix without a loop.

4. What does axis=1 do?

5. Compare loc and iloc.

6. Fill missing values and explain your choice.

7. Calculate the share of each row within its group.

8. Choose a chart for four different questions.

9. Why is the data split before scaling?

10. Give three leakage examples.

11. Write a pipeline from memory.

12. When is accuracy useless?

13. Explain precision and recall.

14. How do you recognise overfitting?

15. What exactly must be saved with a model?

16. List the five steps of a training loop.
```

---

# ⚡ 16. One-Minute Revision

```text
SHAPE
→ Check it first

SPLIT
→ Before learning

PIPELINE
→ Always

BASELINE
→ Always

METRIC
→ Depends on the cost of errors

TEST SET
→ Once

SEED
→ Repeatable
```

---

# ✅ 17. Chapter Completion Checklist

```text
AI & ML
☐ Arrays and shapes
☐ Broadcasting
☐ Axis
☐ pandas selection
☐ groupby and merge
☐ Charts
☐ Split
☐ Leakage
☐ Preprocessing
☐ Pipeline
☐ Metrics
☐ Overfitting
☐ Cross-validation
☐ Serialization
```

---

# 🚀 Next Chapter

```text
17. Professional Python Engineering
        ↓
18. Python for Data Engineering
        ↓
19. Python for AI & Machine Learning
        ↓
19. Revision — Python for AI & Machine Learning
        ↓
20. Professional Python Project Structure
```

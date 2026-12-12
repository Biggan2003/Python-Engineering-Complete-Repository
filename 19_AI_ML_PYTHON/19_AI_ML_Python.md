# 🐍 Python Engineering — 19. Python for AI & Machine Learning

> **Purpose:** Learn the Python tools behind machine learning and the correct workflow from raw data to a saved, evaluated model.
>
> This chapter moves from NumPy arrays, broadcasting, and linear algebra to pandas, visualization, and scikit-learn: preprocessing, splitting, training, evaluation, pipelines, and model serialization.
>
> **Important:** Training a model takes two lines of code. Getting *honest* results takes understanding: most machine-learning mistakes are data mistakes, not algorithm mistakes.

---

# 🗺️ Chapter Roadmap

```text
19. Python for AI & Machine Learning
│
├── 01. NumPy
│   ├── Fundamentals
│   ├── Shapes & Dimensions
│   ├── Indexing & Boolean Masks
│   ├── Views vs Copies
│   ├── Vectorization
│   ├── Broadcasting
│   ├── Axis Operations
│   ├── Linear Algebra
│   └── Random Numbers
│
├── 02. Pandas
│   ├── Series & DataFrames
│   ├── Selecting Data
│   ├── Filtering
│   ├── Cleaning & Preprocessing
│   ├── GroupBy & Aggregation
│   └── Merge, Join & Concatenation
│
├── 03. Visualization
│   ├── Matplotlib
│   └── Choosing a Chart
│
├── 04. Machine Learning Foundations
│   ├── What is Machine Learning?
│   ├── Scikit-learn Fundamentals
│   ├── Train / Test Splitting
│   └── Data Leakage
│
├── 05. Modelling
│   ├── Feature Preprocessing
│   ├── Training & Prediction
│   ├── Evaluation
│   ├── Cross-Validation
│   ├── Overfitting
│   ├── ML Pipelines
│   └── Hyperparameter Tuning
│
└── 06. Production
    ├── Model Serialization
    ├── Reproducibility
    ├── Beyond scikit-learn
    └── Practical Example
```

```bash
python -m pip install numpy pandas matplotlib scikit-learn
```

---

# 🔢 01. NumPy Fundamentals

**NumPy provides the `ndarray`: a fast, fixed-size, multi-dimensional array whose elements all have the same type.**
Python lists store references to separate objects. An array stores raw numbers side by side in memory, and the calculation runs in compiled C code.
Almost every scientific and AI library in Python is built on this idea.

```python
import numpy as np

a = np.array([1, 2, 3])
b = np.array([10, 20, 30])

print(a + b)            # element by element
print(a * 2)
print([1, 2, 3] * 2)    # a list is repeated instead
print(a.dtype.kind, a.shape, a.ndim, a.size)
```

Output:

```text
[11 22 33]
[2 4 6]
[1, 2, 3, 1, 2, 3]
i (3,) 1 3
```

### Creating arrays

```python
import numpy as np

print(np.zeros(3))
print(np.arange(0, 10, 3))
print(np.linspace(0, 1, 5))
print(np.eye(2))
```

Output:

```text
[0. 0. 0.]
[0 3 6 9]
[0.   0.25 0.5  0.75 1.  ]
[[1. 0.]
 [0. 1.]]
```

### ⚠️ Data types

```python
import numpy as np

integers = np.array([1, 2, 3])
integers[0] = 9.7              # silently cut off
print(integers)

small = np.array([250], dtype=np.uint8)
print(small + np.uint8(10))    # overflow: 260 does not fit into 8 bits
```

Output:

```text
[9 2 3]
[4]
```

Image data is usually `uint8`, so convert it to `float32` before calculating.

---

# 📐 02. Arrays, Shapes & Dimensions

**The shape is a tuple with the length of every dimension, and reading it correctly solves most NumPy and deep-learning errors.**

```text
shape ()           → a single number (scalar)
shape (3,)         → vector with 3 values
shape (2, 3)       → matrix: 2 rows, 3 columns
shape (32, 28, 28) → 32 grayscale images of 28 × 28 pixels
```

```python
import numpy as np

matrix = np.arange(6).reshape(2, 3)
print(matrix)

print(matrix.T.shape)                 # swap rows and columns
print(matrix.reshape(3, -1).shape)    # -1: calculate this length
print(matrix.ravel())                 # flatten to one dimension

vector = np.array([1, 2, 3])
print(vector.reshape(1, -1).shape, vector.reshape(-1, 1).shape)
```

Output:

```text
[[0 1 2]
 [3 4 5]]
(3, 2)
(3, 2)
[0 1 2 3 4 5]
(1, 3) (3, 1)
```

⚠️ `T` and `reshape(3, 2)` both give the shape `(3, 2)`, but the values are arranged **differently**. `reshape` keeps the reading order; `T` swaps the axes.

### Combining

```python
import numpy as np

a = np.array([[1, 2]])
b = np.array([[3, 4]])

print(np.concatenate([a, b], axis=0).shape)   # more rows
print(np.concatenate([a, b], axis=1).shape)   # more columns
print(np.stack([a, b]).shape)                 # a new dimension
```

Output:

```text
(2, 2)
(1, 4)
(2, 1, 2)
```

---

# 🔍 03. Indexing & Boolean Masks

**Arrays can be selected by position, by slices in every dimension, and by a condition.**

```python
import numpy as np

data = np.array([[10, 20, 30], [40, 50, 60]])

print(data[0, 1])        # row 0, column 1
print(data[:, 1])        # the whole column 1
print(data[0, ::-1])     # row 0, reversed

mask = data > 25
print(mask)
print(data[mask])

# Combine conditions with & and |, and use parentheses.
print(data[(data > 15) & (data < 55)])

print(np.where(data > 25, data, 0))
```

Output:

```text
20
[20 50]
[30 20 10]
[[False False  True]
 [ True  True  True]]
[30 40 50 60]
[20 30 40 50]
[[ 0  0 30]
 [40 50 60]]
```

⚠️ `and` / `or` do not work with arrays and raise `ValueError: The truth value of an array ... is ambiguous`.

---

# 🪞 04. Views vs Copies

**A slice of an array is a *view* of the same memory, not a copy; changing the view changes the original.**
This is different from lists, where slicing creates a new list.

```python
import numpy as np

original = np.array([1, 2, 3, 4])

view = original[1:3]
view[0] = 99
print(original)

safe = original[1:3].copy()
safe[0] = 0
print(original)

print(np.shares_memory(original, view), np.shares_memory(original, safe))
```

Output:

```text
[ 1 99  3  4]
[ 1 99  3  4]
True False
```

```text
Slice          → view
Boolean mask   → copy
Integer list   → copy
.copy()        → copy
```

---

# ⚡ 05. Vectorization

**Vectorization replaces a Python loop with an operation on the whole array.**
The loop still exists, but it runs in compiled code, often 10 to 100 times faster. The code is also shorter and closer to the mathematics.

```python
from time import perf_counter

import numpy as np

values = np.random.default_rng(0).random(200_000)

start = perf_counter()
loop = sum(value * value for value in values)
loop_time = perf_counter() - start

start = perf_counter()
vectorized = np.sum(values ** 2)
vector_time = perf_counter() - start

print(np.isclose(loop, vectorized), "faster:", vector_time * 5 < loop_time)
```

Output:

```text
True faster: True
```

### Thinking in arrays

```python
import numpy as np

celsius = np.array([0.0, 25.0, 100.0])
print(celsius * 9 / 5 + 32)

# Standardize: mean 0, standard deviation 1.
scores = np.array([50.0, 60.0, 70.0])
print((scores - scores.mean()) / scores.std())
```

Output:

```text
[ 32.  77. 212.]
[-1.22474487  0.          1.22474487]
```

---

# 📡 06. Broadcasting

**Broadcasting lets NumPy combine arrays with different shapes by stretching dimensions of length 1 without copying data.**

### The rule

Compare the shapes **from right to left**. Two dimensions are compatible when they are equal or when one of them is 1. Missing dimensions on the left count as 1.

```text
(2, 3) + (3,)    → (3,) is treated as (1, 3) → works, result (2, 3)
(2, 3) + (2, 1)  → works, result (2, 3)
(2, 3) + (2,)    → 3 vs 2 → error
```

```python
import numpy as np

matrix = np.array([[1, 2, 3], [4, 5, 6]])

print(matrix + np.array([10, 20, 30]))       # added to every row
print(matrix + np.array([[100], [200]]))     # added to every column

try:
    matrix + np.array([1, 2])
except ValueError as error:
    print(error)
```

Output:

```text
[[11 22 33]
 [14 25 36]]
[[101 102 103]
 [204 205 206]]
operands could not be broadcast together with shapes (2,3) (2,)
```

### A dangerous surprise

```python
import numpy as np

prediction = np.array([[1.0], [2.0], [3.0]])   # shape (3, 1)
target = np.array([1.0, 2.0, 3.0])             # shape (3,)

# No error, but the result is a 3 × 3 matrix instead of 3 differences.
print((prediction - target).shape)
print((prediction.ravel() - target).shape)
```

Output:

```text
(3, 3)
(3,)
```

This is a classic hidden bug in loss functions. Print the shapes whenever a result looks strange.

---

# 🧭 07. Axis Operations

**`axis` names the dimension that disappears during an aggregation.**

```python
import numpy as np

scores = np.array([
    [80, 90, 70],      # student 1
    [60, 75, 90],      # student 2
])

print(scores.mean())            # everything
print(scores.mean(axis=0))      # over rows: one value per column
print(scores.mean(axis=1))      # over columns: one value per row
print(scores.argmax(axis=1))    # position of the best score

# keepdims=True keeps the dimension, so that broadcasting works.
print(scores - scores.mean(axis=1, keepdims=True))
```

Output:

```text
77.5
[70.  82.5 80. ]
[80. 75.]
[1 2]
[[  0.  10. -10.]
 [-15.   0.  15.]]
```

---

# 🧮 08. Numerical & Linear Algebra Operations

**Linear algebra is the language of machine learning: data is a matrix, and most models multiply it by weights.**
`@` is matrix multiplication, while `*` multiplies element by element.

```python
import numpy as np

# 3 houses with 2 features: size and number of rooms.
X = np.array([[50.0, 2.0], [80.0, 3.0], [120.0, 4.0]])
weights = np.array([1.5, 10.0])
bias = 5.0

# (3, 2) @ (2,) → (3,): one prediction per house.
print(X @ weights + bias)

a = np.array([[1, 2], [3, 4]])
b = np.array([[0, 1], [1, 0]])
print(a @ b)
print(a * b)
```

Output:

```text
[100. 155. 225.]
[[2 1]
 [4 3]]
[[0 2]
 [3 0]]
```

### Shape rule

```text
(n, m) @ (m, k) → (n, k)
     └───┘ inner lengths must match
```

### Useful functions

```python
import numpy as np

A = np.array([[2.0, 1.0], [1.0, 3.0]])
b = np.array([5.0, 10.0])

# Solve A x = b. More accurate and faster than using the inverse.
x = np.linalg.solve(A, b)
print(x, np.allclose(A @ x, b))

u = np.array([3.0, 4.0])
v = np.array([4.0, 3.0])
print(np.linalg.norm(u))

# Cosine similarity: how similar are two directions?
# Used for text embeddings and recommendations.
print(round(float(u @ v / (np.linalg.norm(u) * np.linalg.norm(v))), 2))
```

Output:

```text
[1. 3.] True
5.0
0.96
```

---

# 🎲 09. Random Numbers

**Use a generator object with a seed, so that experiments can be repeated exactly.**

```python
import numpy as np

rng = np.random.default_rng(seed=42)

print(rng.integers(0, 10, size=3).shape)
print(abs(rng.normal(loc=0, scale=1, size=100_000).mean()) < 0.02)

# The same seed gives the same numbers.
first = np.random.default_rng(1).random(3)
second = np.random.default_rng(1).random(3)
print((first == second).all())
```

Output:

```text
(3,)
True
True
```

---

# 🐼 10. Pandas Series & DataFrames

**A `Series` is a labelled one-dimensional array; a `DataFrame` is a table in which every column is a Series.**
The labels are called the **index**. pandas aligns data by label, not by position.

```python
import pandas as pd

data = pd.DataFrame({
    "name": ["Alice", "Bob", "Carl", "Dina"],
    "age": [25, 32, 47, 19],
    "city": ["Dhaka", "Sylhet", "Dhaka", "Khulna"],
})

print(data.shape)
print(list(data.columns))
print(type(data["age"]).__name__, type(data[["age"]]).__name__)
print(data["age"].describe()[["mean", "min", "max"]].to_dict())
```

Output:

```text
(4, 3)
['name', 'age', 'city']
Series DataFrame
{'mean': 30.75, 'min': 19.0, 'max': 47.0}
```

### First look at unknown data

```text
data.head()              → first rows
data.info()              → columns, types, missing values, memory
data.describe()          → statistics of numeric columns
data.isna().sum()        → missing values per column
data["city"].value_counts() → frequency of each value
data.duplicated().sum()  → repeated rows
```

### Alignment by label

```python
import pandas as pd

a = pd.Series([1, 2], index=["x", "y"])
b = pd.Series([10, 20], index=["y", "z"])

print((a + b).to_dict())
```

Output:

```text
{'x': nan, 'y': 12.0, 'z': nan}
```

---

# 🎯 11. Selecting & Filtering Data

**`.loc` selects by label, `.iloc` selects by position, and a boolean condition selects rows.**

```python
import pandas as pd

data = pd.DataFrame(
    {"age": [25, 32, 47], "city": ["Dhaka", "Sylhet", "Dhaka"]},
    index=["alice", "bob", "carl"],
)

print(data.loc["bob", "age"])
print(data.iloc[0, 1])
print(data.loc["alice":"bob"].shape)     # label slices INCLUDE the end
print(data.iloc[0:1].shape)              # position slices exclude it

# Rows where both conditions are true.
print(data[(data["age"] > 30) & (data["city"] == "Dhaka")].index.tolist())
print(data[data["city"].isin(["Sylhet", "Khulna"])].index.tolist())
print(data.query("age < 30 or city == 'Sylhet'").index.tolist())
```

Output:

```text
32
Dhaka
(2, 2)
(1, 2)
['carl']
['bob']
['alice', 'bob']
```

### ⚠️ Changing a selection

```python
import pandas as pd

data = pd.DataFrame({"age": [17, 30], "group": ["?", "?"]})

# Wrong: data[data["age"] < 18]["group"] = "minor"
#        changes a temporary copy; the original stays the same.

# Correct: one single .loc with row and column.
data.loc[data["age"] < 18, "group"] = "minor"
data.loc[data["age"] >= 18, "group"] = "adult"

print(data["group"].tolist())
```

Output:

```text
['minor', 'adult']
```

---

# 🧹 12. Data Cleaning & Preprocessing

**Cleaning makes the data correct and consistent before any analysis; every decision should be deliberate and documented.**

```python
import pandas as pd

data = pd.DataFrame({
    "age": [25, None, 47, 200],
    "income": [30_000, 42_000, None, 51_000],
    "gender": ["F", "f ", "M", None],
})

print(data.isna().sum().to_dict())

# Impossible values are errors, so treat them as missing.
data["age"] = data["age"].where(data["age"].between(0, 120))

# The median is not influenced by extreme values.
data["age"] = data["age"].fillna(data["age"].median())

# Remember that the value was missing: this can be useful information.
data["income_missing"] = data["income"].isna()
data["income"] = data["income"].fillna(data["income"].median())

data["gender"] = data["gender"].str.strip().str.upper().fillna("UNKNOWN")

print(data)
```

Output:

```text
{'age': 1, 'income': 1, 'gender': 1}
    age   income   gender  income_missing
0  25.0  30000.0        F           False
1  36.0  42000.0        F           False
2  47.0  42000.0        M            True
3  36.0  51000.0  UNKNOWN           False
```

### What to do with missing values?

| Option | When |
|---|---|
| Remove the row | Few rows, missing at random |
| Remove the column | Most values are missing |
| Fill with median / most frequent | Simple, common start |
| Add an "is missing" column | The absence has a meaning |
| Ask the data owner | Always worth trying first |

⚠️ For machine learning, the filling value must be calculated from the **training data only**. The sections on data leakage and pipelines show how.

---

# 📊 13. Filtering, GroupBy & Aggregation

**`groupby` follows the idea split → apply → combine: split rows into groups, calculate for each group, and combine the results.**

```python
import pandas as pd

sales = pd.DataFrame({
    "city": ["Dhaka", "Dhaka", "Sylhet", "Sylhet", "Khulna"],
    "product": ["tea", "rice", "tea", "tea", "rice"],
    "amount": [100, 250, 80, 120, 60],
})

summary = (
    sales.groupby("city")
    .agg(total=("amount", "sum"), average=("amount", "mean"), orders=("amount", "size"))
    .sort_values("total", ascending=False)
)
print(summary)

# transform returns one value per ORIGINAL row.
sales["share"] = sales["amount"] / sales.groupby("city")["amount"].transform("sum")
print(sales["share"].round(2).tolist())

print(sales.pivot_table(index="city", columns="product", values="amount", aggfunc="sum", fill_value=0))
```

Output:

```text
        total  average  orders
city
Dhaka     350    175.0       2
Sylhet    200    100.0       2
Khulna     60     60.0       1
[0.29, 0.71, 0.4, 0.6, 1.0]
product  rice  tea
city
Dhaka     250  100
Khulna     60    0
Sylhet      0  200
```

---

# 🔗 14. Merge, Join & Concatenation

**`merge` combines tables by a key column, `join` combines by index, and `concat` puts tables below or beside each other.**

```python
import pandas as pd

students = pd.DataFrame({"id": [1, 2, 3], "name": ["Alice", "Bob", "Carl"]})
scores = pd.DataFrame({"id": [1, 1, 4], "score": [80, 90, 70]})

print(len(students.merge(scores, on="id", how="inner")))
print(students.merge(scores, on="id", how="left"))

january = pd.DataFrame({"day": [1], "sales": [10]})
february = pd.DataFrame({"day": [1], "sales": [20]})
print(pd.concat([january, february], ignore_index=True))
```

Output:

```text
2
   id   name  score
0   1  Alice   80.0
1   1  Alice   90.0
2   2    Bob    NaN
3   3   Carl    NaN
   day  sales
0    1     10
1    1     20
```

| `how` | Keeps |
|---|---|
| `inner` | Keys in both tables |
| `left` | All keys of the left table |
| `right` | All keys of the right table |
| `outer` | All keys of both tables |

Check the number of rows before and after every merge.

---

# 📈 15. Matplotlib & Data Visualization

**Visualization shows patterns, errors, and extreme values that summary numbers hide.**
Matplotlib draws on **axes** (one chart) inside a **figure** (the whole picture). Use the object-oriented style with `fig, ax`.

```python
import matplotlib.pyplot as plt
import numpy as np

rng = np.random.default_rng(0)
size = rng.uniform(30, 150, 80)
price = size * 1.5 + rng.normal(0, 15, 80)

fig, (left, right) = plt.subplots(1, 2, figsize=(9, 3.5), constrained_layout=True)

left.scatter(size, price, alpha=0.6)
left.set(title="Price by size", xlabel="Size (m²)", ylabel="Price (thousand)")

right.hist(price, bins=15, edgecolor="white")
right.set(title="Distribution of prices", xlabel="Price (thousand)", ylabel="Houses")

# Save to a file. In a notebook or window use plt.show().
fig.savefig("houses.png", dpi=150)
plt.close(fig)

print("saved")
```

Output:

```text
saved
```

### Choosing a chart

| Question | Chart |
|---|---|
| How does a value change over time? | Line |
| How do categories compare? | Bar |
| How are values distributed? | Histogram, box plot |
| Are two numbers related? | Scatter |
| How do many variables correlate? | Heatmap |

### Good charts

```text
Clear title, axis labels, and units
Bar charts start at zero
No 3D effects and no unnecessary colours
One message per chart
Colours that colour-blind readers can distinguish
```

---

# 🧠 16. What Is Machine Learning?

**Machine learning means that a program learns a rule from examples instead of receiving the rule from a programmer.**

```text
Traditional:       rules + data     → answers
Machine learning:  data + answers   → rules (the model)
```

| Type | Data | Examples |
|---|---|---|
| Supervised: regression | Inputs + a number | House price, temperature |
| Supervised: classification | Inputs + a class | Spam or not, diagnosis |
| Unsupervised | Inputs only | Customer groups, anomalies |
| Reinforcement | Actions + rewards | Games, robotics |

### Vocabulary

```text
Feature (X)  → an input column
Target (y)   → the value to predict
Sample       → one row
Training     → finding good parameters from data
Inference    → using the trained model for new data
Parameter    → learned by the model (weights)
Hyperparameter → chosen by you (depth of a tree)
```

### When NOT to use it

If a simple rule solves the problem, use the rule. Machine learning needs suitable data, tolerance for errors, and continuous monitoring.

---

# 🛠️ 17. Scikit-learn Fundamentals

**scikit-learn offers many algorithms behind one consistent interface, so changing the model changes one line.**

| Method | Purpose | Objects |
|---|---|---|
| `fit(X, y)` | Learn from data | All |
| `predict(X)` | Predict values | Models |
| `predict_proba(X)` | Class probabilities | Many classifiers |
| `transform(X)` | Change data | Preprocessors |
| `fit_transform(X)` | Learn and change (**training data only**) | Preprocessors |
| `score(X, y)` | Default metric | Models |

```python
import numpy as np
from sklearn.linear_model import LinearRegression

# X must be 2-dimensional: (samples, features).
X = np.array([[1.0], [2.0], [3.0], [4.0]])
y = np.array([5.0, 7.0, 9.0, 11.0])          # the rule is y = 2x + 3

model = LinearRegression()
model.fit(X, y)

# Attributes ending with "_" were learned during fit().
print(model.coef_.round(2), round(float(model.intercept_), 2))
print(model.predict([[10.0]]).round(2))
```

Output:

```text
[2.] 3.0
[23.]
```

⚠️ Passing a one-dimensional `X` raises an error. Use `X.reshape(-1, 1)` for a single feature.

---

# ✂️ 18. Train / Test Splitting

**A model must be evaluated on data that it has never seen, otherwise you measure memory instead of learning.**

```text
All data
├── Training set (about 60–80 %)  → fit the model
├── Validation set or
│   cross-validation              → choose model and hyperparameters
└── Test set (about 10–20 %)      → one honest final evaluation
```

```python
import numpy as np
from sklearn.model_selection import train_test_split

X = np.arange(200).reshape(100, 2)
y = np.array([0] * 90 + [1] * 10)        # only 10 % belong to class 1

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    stratify=y,            # keep the class proportions in both parts
    random_state=42,       # repeatable
)

print(X_train.shape, X_test.shape)
print(int(y_train.sum()), int(y_test.sum()))
```

Output:

```text
(80, 2) (20, 2)
8 2
```

### When a random split is wrong

```text
Time series             → train on the past, test on the future (TimeSeriesSplit)
Several rows per person → keep a person in one part only (GroupShuffleSplit)
Duplicates              → remove them before splitting
```

---

# 🚱 19. Data Leakage

**Data leakage means that information from the test set, or from the future, reaches the model during training.**
Results then look excellent in development and collapse in production. It is the most expensive mistake in applied machine learning.

This experiment uses **random** labels, so an honest accuracy must be about 50 %:

```python
import numpy as np
from sklearn.feature_selection import SelectKBest, f_classif
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import cross_val_score
from sklearn.pipeline import make_pipeline

rng = np.random.default_rng(0)
X = rng.normal(size=(100, 5000))
y = rng.integers(0, 2, size=100)         # pure chance

# ❌ Wrong: the selection has already seen all labels, also the test ones.
X_selected = SelectKBest(f_classif, k=20).fit_transform(X, y)
wrong = cross_val_score(LogisticRegression(), X_selected, y).mean()

# ✅ Correct: the selection is repeated inside every training part.
pipeline = make_pipeline(SelectKBest(f_classif, k=20), LogisticRegression())
correct = cross_val_score(pipeline, X, y).mean()

print("with leakage looks great:", wrong > 0.8)
print("honest result is chance :", correct < 0.65)
```

Output:

```text
with leakage looks great: True
honest result is chance : True
```

### Typical sources

```text
Scaling or filling missing values before the split
Selecting features with the whole dataset
A column that is only known afterwards ("cancellation_reason")
The same customer in the training and test data
Random split of time-dependent data
```

**Rule:** split first, then call `fit` on the training data only. A pipeline does this automatically.

---

# 🧪 20. Feature Preprocessing

**Most models need numbers on comparable scales, so raw columns must be converted.**

| Problem | Tool |
|---|---|
| Different scales | `StandardScaler`, `MinMaxScaler` |
| Categories without order (city) | `OneHotEncoder` |
| Categories with order (low, medium, high) | `OrdinalEncoder` |
| Missing values | `SimpleImputer` |
| Text | `TfidfVectorizer` or embeddings |

```python
import numpy as np
from sklearn.preprocessing import OneHotEncoder, StandardScaler

train = np.array([[20.0], [30.0], [40.0]])
test = np.array([[50.0]])

scaler = StandardScaler().fit(train)         # learns mean and deviation
print(scaler.transform(train).round(2).ravel())
print(scaler.transform(test).round(2).ravel())   # the same values are used

encoder = OneHotEncoder(handle_unknown="ignore", sparse_output=False)
encoder.fit([["Dhaka"], ["Sylhet"]])
print(encoder.get_feature_names_out(["city"]).tolist())
print(encoder.transform([["Sylhet"], ["Unknown"]]))
```

Output:

```text
[-1.22  0.    1.22]
[2.45]
['city_Dhaka', 'city_Sylhet']
[[0. 1.]
 [0. 0.]]
```

### Which models need scaling?

```text
Yes → linear models with regularization, k-nearest neighbours, SVM, neural networks
No  → decision trees, random forests, gradient boosting
```

---

# 🏋️ 21. Model Training & Prediction

**Start with a simple baseline, then check whether a more complex model is really better.**

```python
from sklearn.datasets import load_breast_cancer
from sklearn.dummy import DummyClassifier
from sklearn.ensemble import RandomForestClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler

X, y = load_breast_cancer(return_X_y=True)
X_train, X_test, y_train, y_test = train_test_split(
    X, y, stratify=y, random_state=0
)

models = {
    "baseline": DummyClassifier(strategy="most_frequent"),
    "logistic": make_pipeline(StandardScaler(), LogisticRegression()),
    "forest": RandomForestClassifier(random_state=0),
}

for name, model in models.items():
    model.fit(X_train, y_train)
    print(f"{name:9} {model.score(X_test, y_test):.2f}")
```

Example output:

```text
baseline  0.63
logistic  0.96
forest    0.94
```

The simple model is at least as good as the complex one here. Without the baseline you would not know that 63 % is possible without any learning.

### Algorithm overview

| Algorithm | Strength | Weakness |
|---|---|---|
| Linear / logistic regression | Fast, explainable, strong baseline | Only linear relations |
| Decision tree | Easy to understand | Overfits easily |
| Random forest | Robust, little tuning | Larger and slower |
| Gradient boosting | Often the best for tables | Needs tuning |
| k-nearest neighbours | Simple idea | Slow prediction |
| Neural network | Images, text, audio | Much data and computing power |

---

# 📏 22. Model Evaluation

**The right metric depends on the cost of each kind of error, and accuracy alone is often misleading.**

### The accuracy trap

If 1 % of payments are fraud, a model that always says "no fraud" has 99 % accuracy and is useless.

```python
from sklearn.metrics import (
    accuracy_score,
    confusion_matrix,
    f1_score,
    precision_score,
    recall_score,
)

#          10 cases: 1 = fraud
actual    = [0, 0, 0, 0, 0, 0, 1, 1, 1, 1]
predicted = [0, 0, 0, 0, 0, 1, 1, 1, 0, 0]

print(confusion_matrix(actual, predicted))
print("accuracy ", accuracy_score(actual, predicted))
print("precision", round(precision_score(actual, predicted), 2))
print("recall   ", recall_score(actual, predicted))
print("f1       ", round(f1_score(actual, predicted), 2))
```

Output:

```text
[[5 1]
 [2 2]]
accuracy  0.7
precision 0.67
recall    0.5
f1        0.57
```

### Reading the confusion matrix

```text
                 Predicted 0        Predicted 1
Actual 0         5 true negatives   1 false positive
Actual 1         2 false negatives  2 true positives
```

| Metric | Question | Important when |
|---|---|---|
| Precision | How many alarms were correct? | False alarms are expensive (spam filter) |
| Recall | How many real cases were found? | Missed cases are dangerous (disease) |
| F1 | Balance of both | Classes are unbalanced |
| ROC AUC | How well are the classes ranked? | Comparing models |

### Regression metrics

```python
import numpy as np
from sklearn.metrics import mean_absolute_error, r2_score, root_mean_squared_error

actual = np.array([100, 200, 300])
predicted = np.array([110, 190, 340])

print(mean_absolute_error(actual, predicted))
print(round(root_mean_squared_error(actual, predicted), 2))
print(round(r2_score(actual, predicted), 3))
```

Output:

```text
20.0
24.49
0.91
```

```text
MAE   → average error in the original unit
RMSE  → punishes large errors more
R²    → 1 is perfect, 0 is as good as always predicting the mean
```

---

# 🔁 23. Cross-Validation

**Cross-validation trains and tests several times with different parts of the data and reports the average, which is more reliable than a single split.**

```text
Fold 1: [TEST ][train][train][train][train]
Fold 2: [train][TEST ][train][train][train]
Fold 3: [train][train][TEST ][train][train]
Fold 4: [train][train][train][TEST ][train]
Fold 5: [train][train][train][train][TEST ]
```

```python
from sklearn.datasets import load_iris
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import cross_val_score
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler

X, y = load_iris(return_X_y=True)
model = make_pipeline(StandardScaler(), LogisticRegression())

scores = cross_val_score(model, X, y, cv=5)

print(len(scores), round(scores.mean(), 2), "±", round(scores.std(), 2))
```

Output:

```text
5 0.96 ± 0.04
```

The spread tells you how much you can trust a small difference between two models.

---

# 🎭 24. Overfitting & Underfitting

**An overfitted model memorizes the training data and fails on new data; an underfitted model is too simple to learn the pattern at all.**

| | Training score | Test score | Remedy |
|---|---|---|---|
| Underfitting | Low | Low | Better features, stronger model |
| Good fit | High | Similar | — |
| Overfitting | Very high | Clearly lower | More data, simpler model, regularization |

```python
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeRegressor

rng = np.random.default_rng(0)
X = rng.uniform(0, 6, size=(200, 1))
y = np.sin(X).ravel() + rng.normal(0, 0.3, 200)      # pattern + noise
X_train, X_test, y_train, y_test = train_test_split(X, y, random_state=0)

results = {}
for depth in (1, 4, None):
    tree = DecisionTreeRegressor(max_depth=depth, random_state=0).fit(X_train, y_train)
    results[depth] = (tree.score(X_train, y_train), tree.score(X_test, y_test))

print("unlimited tree memorizes:", results[None][0] > 0.99)
print("limited tree is better on new data:", results[4][1] > results[None][1])
print("too simple is worst on training data:", results[1][0] < results[4][0])
```

Output:

```text
unlimited tree memorizes: True
limited tree is better on new data: True
too simple is worst on training data: True
```

---

# 🏭 25. ML Pipelines

**A `Pipeline` connects preprocessing and the model into one object that is trained, evaluated, and saved together.**
It prevents leakage, removes repeated code, and guarantees that new data is treated exactly like the training data.
`ColumnTransformer` applies different steps to different columns.

```python
import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.impute import SimpleImputer
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler

X = pd.DataFrame({
    "age": [22, 35, None, 58, 41, 29],
    "income": [20, 48, 39, 90, 65, 30],
    "city": ["Dhaka", "Sylhet", "Dhaka", "Khulna", "Sylhet", "Dhaka"],
})
y = [0, 1, 0, 1, 1, 0]

numeric = Pipeline([
    ("fill", SimpleImputer(strategy="median")),
    ("scale", StandardScaler()),
])

preprocess = ColumnTransformer([
    ("numeric", numeric, ["age", "income"]),
    ("category", OneHotEncoder(handle_unknown="ignore"), ["city"]),
])

model = Pipeline([
    ("preprocess", preprocess),
    ("classifier", LogisticRegression()),
])

model.fit(X, y)

# Missing age and an unknown city are handled automatically.
new = pd.DataFrame({"age": [None, 25], "income": [95, 18], "city": ["Rajshahi", "Dhaka"]})
print(model.predict(new))
```

Output:

```text
[1 0]
```

---

# 🎛️ 26. Hyperparameter Tuning

**Tuning searches for good hyperparameters with cross-validation on the training data; the test set is used only once, at the end.**

```python
from sklearn.datasets import load_wine
from sklearn.model_selection import GridSearchCV, train_test_split
from sklearn.neighbors import KNeighborsClassifier
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler

X, y = load_wine(return_X_y=True)
X_train, X_test, y_train, y_test = train_test_split(X, y, stratify=y, random_state=0)

pipeline = Pipeline([("scale", StandardScaler()), ("knn", KNeighborsClassifier())])

# step name + two underscores + parameter name
grid = {"knn__n_neighbors": [1, 5, 15], "knn__weights": ["uniform", "distance"]}

search = GridSearchCV(pipeline, grid, cv=5)
search.fit(X_train, y_train)

print(len(search.cv_results_["params"]), "combinations")
print(search.score(X_test, y_test) > 0.9)
```

Output:

```text
6 combinations
True
```

`RandomizedSearchCV` is usually more efficient when there are many hyperparameters.

---

# 💾 27. Model Serialization

**Serialization saves the trained pipeline to a file, so that another program can use it without training again.**

```python
import json
from pathlib import Path

import joblib
import sklearn
from sklearn.datasets import load_iris
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler

X, y = load_iris(return_X_y=True)
model = make_pipeline(StandardScaler(), LogisticRegression()).fit(X, y)

# Save the WHOLE pipeline, including preprocessing.
joblib.dump(model, "model.joblib")

# Save what is needed to understand and reproduce the model.
Path("model.json").write_text(
    json.dumps({"sklearn": sklearn.__version__, "features": X.shape[1], "version": 1}),
    encoding="utf-8",
)

loaded = joblib.load("model.joblib")
print((loaded.predict(X) == model.predict(X)).all())
```

Output:

```text
True
```

### 🚨 Security Rule

`joblib` and `pickle` files can execute code while loading. **Never load a model file from an untrusted source.** Safer formats are `safetensors` (weights only), ONNX, or `skops`.

### ⚠️ Versions

Load a model with the same scikit-learn version that created it. Other versions are not guaranteed to work and may give wrong results.

---

# 🔬 28. Reproducibility

**Someone else, or you in six months, must be able to repeat the experiment and get the same result.**

```text
☐ Fixed random seeds
☐ Exact library versions
☐ Version or checksum of the dataset
☐ Code version (Git commit)
☐ All hyperparameters
☐ Metrics with the split that was used
```

Tools such as MLflow or Weights & Biases record this automatically.

---

# 🤖 29. Beyond Scikit-learn

| Need | Library |
|---|---|
| Best results on tables | XGBoost, LightGBM, CatBoost |
| Neural networks | PyTorch, TensorFlow / Keras |
| Language and vision models | Hugging Face Transformers |
| Large language model applications | Provider SDKs, retrieval with a vector database |
| Serving a model | FastAPI, BentoML |

### What a neural network adds

A training loop makes visible what `fit()` hides (install with `python -m pip install torch`):

```python
import torch
from torch import nn

torch.manual_seed(0)

X = torch.linspace(-1, 1, 100).reshape(-1, 1)
y = 3 * X + 2

model = nn.Linear(1, 1)
optimizer = torch.optim.SGD(model.parameters(), lr=0.1)
loss_function = nn.MSELoss()

for epoch in range(300):
    prediction = model(X)                 # 1. forward pass
    loss = loss_function(prediction, y)   # 2. measure the error
    optimizer.zero_grad()                 # 3. clear old gradients
    loss.backward()                       # 4. calculate new gradients
    optimizer.step()                      # 5. improve the weights

print(round(model.weight.item(), 2), round(model.bias.item(), 2))
```

Output:

```text
3.0 2.0
```

The model discovered `y = 3x + 2` from examples only. Large models follow the same five steps with billions of weights.

---

# 🧪 30. Complete Practical Example

A complete, honest workflow: predict whether a customer will leave (churn).

```python
import joblib
import numpy as np
import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.dummy import DummyClassifier
from sklearn.impute import SimpleImputer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import classification_report, recall_score
from sklearn.model_selection import GridSearchCV, train_test_split
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler

SEED = 42
NUMERIC = ["months", "monthly_fee", "support_calls"]
CATEGORICAL = ["plan"]


# 1. Create realistic example data with missing values.
def create_data(rows=1500):
    rng = np.random.default_rng(SEED)
    data = pd.DataFrame({
        "months": rng.integers(1, 60, rows),
        "monthly_fee": rng.normal(50, 15, rows).round(2),
        "support_calls": rng.poisson(2, rows),
        "plan": rng.choice(["basic", "plus", "pro"], rows, p=[0.5, 0.3, 0.2]),
    })

    # New customers with many support calls leave more often.
    risk = -1.0 - 0.06 * data["months"] + 0.9 * data["support_calls"]
    risk -= 1.0 * (data["plan"] == "pro")
    data["churn"] = (rng.random(rows) < 1 / (1 + np.exp(-risk))).astype(int)

    data.loc[data.sample(frac=0.05, random_state=SEED).index, "monthly_fee"] = np.nan
    return data


# 2. Preprocessing and model in one object.
def build_model():
    numeric = Pipeline([
        ("fill", SimpleImputer(strategy="median")),
        ("scale", StandardScaler()),
    ])
    preprocess = ColumnTransformer([
        ("numeric", numeric, NUMERIC),
        ("category", OneHotEncoder(handle_unknown="ignore"), CATEGORICAL),
    ])
    return Pipeline([
        ("preprocess", preprocess),
        # balanced: the rarer class gets more weight.
        ("classifier", LogisticRegression(class_weight="balanced", max_iter=1000)),
    ])


def main():
    data = create_data()
    X, y = data[NUMERIC + CATEGORICAL], data["churn"]

    # 3. Split before anything is learned from the data.
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, stratify=y, random_state=SEED
    )

    # 4. Baseline for comparison.
    baseline = DummyClassifier(strategy="most_frequent").fit(X_train, y_train)

    # 5. Tune with cross-validation on the training data only.
    search = GridSearchCV(
        build_model(),
        {"classifier__C": [0.01, 0.1, 1, 10]},
        cv=5,
        scoring="f1",
    ).fit(X_train, y_train)

    # 6. One final evaluation on unseen data.
    model = search.best_estimator_
    report = classification_report(y_test, model.predict(X_test), output_dict=True)

    print("baseline recall:", recall_score(y_test, baseline.predict(X_test)))
    print("model finds most leaving customers:", report["1"]["recall"] > 0.7)
    print("better accuracy than the baseline:",
          report["accuracy"] > baseline.score(X_test, y_test))

    # 7. Explain: which features increase the risk?
    names = model["preprocess"].get_feature_names_out()
    weights = pd.Series(model["classifier"].coef_[0], index=names)
    print("strongest risk factor:", weights.idxmax())
    print("strongest protection :", weights.idxmin())

    # 8. Save, load, and predict for a new customer.
    joblib.dump(model, "churn.joblib")
    customer = pd.DataFrame(
        [{"months": 2, "monthly_fee": None, "support_calls": 7, "plan": "basic"}]
    )
    probability = joblib.load("churn.joblib").predict_proba(customer)[0, 1]
    print("high risk customer:", probability > 0.8)


if __name__ == "__main__":
    main()
```

Output:

```text
baseline recall: 0.0
model finds most leaving customers: True
better accuracy than the baseline: True
strongest risk factor: numeric__support_calls
strongest protection : numeric__months
high risk customer: True
```

### The workflow to remember

```text
Define the question and the metric
                ↓
    Explore and clean the data
                ↓
              Split
                ↓
             Baseline
                ↓
 Pipeline: preprocessing + model
                ↓
   Cross-validation and tuning
                ↓
          One final test
                ↓
 Save the pipeline and monitor it
```

---

# ⚠️ 31. Common Mistakes

```text
❌ fit_transform() on the test data
❌ Preprocessing before the split
❌ Looking at the test set again and again until the result is good
❌ Accuracy for unbalanced classes
❌ No baseline
❌ A feature that is not available at prediction time
❌ Random split for time series
❌ Saving the model without its preprocessing
❌ Loading an untrusted pickle file
❌ Believing that correlation is causation
❌ Ignoring (3, 1) vs (3,) shapes
❌ Python loops over arrays
```

### Responsible use

A model repeats the prejudice in its training data. Before a model affects people — loans, jobs, medicine — compare its errors between groups, protect personal data, explain its limits, and keep a human decision in the process.

---

# 🌍 32. Real-Life Project Applications

```text
E-commerce
→ Recommendations, demand forecasting

Banking
→ Fraud detection, credit risk

Healthcare
→ Supporting diagnosis with human control

Agriculture
→ Yield prediction, plant disease from photos

Language
→ Search, translation, chat assistants

Industry
→ Predictive maintenance from sensor data
```

---

# 🎤 33. Interview Perspective

### Why is NumPy faster than lists?

Values of one type lie side by side in memory, and the loops run in compiled code.

### What is broadcasting?

A rule that combines arrays of different shapes by stretching dimensions of length 1.

### `.loc` vs `.iloc`?

`.loc` uses labels and includes the end of a slice; `.iloc` uses positions and excludes it.

### `fit()` vs `transform()` vs `fit_transform()`?

`fit` learns parameters, `transform` applies them, `fit_transform` does both and belongs only to training data.

### What is data leakage?

Training with information that will not be available in real use, for example scaling with statistics of the test set.

### Precision vs recall?

Precision: how many predicted positives are correct. Recall: how many real positives were found.

### How do you detect and reduce overfitting?

Compare training and validation scores. Use more data, a simpler model, regularization, or early stopping.

### Why use a pipeline?

It prevents leakage and keeps preprocessing and model together for evaluation and deployment.

### Why does a model get worse in production?

The real data changes over time (data drift), so inputs, predictions, and quality must be monitored.

---

# 🧪 34. Final Self-Test — 35 Questions

> **Rule:** Close the notes and answer from memory.

```text
1. Why is a NumPy array faster than a list?

2. What do shape, ndim, and dtype mean?

3. What does reshape(-1, 1) do?

4. How do T and reshape differ?

5. Which selections return a view, and which return a copy?

6. How do you combine two boolean conditions?

7. What is vectorization?

8. State the broadcasting rule.

9. Why is (3, 1) minus (3,) dangerous?

10. What does axis=0 mean in an aggregation?

11. What is the difference between * and @?

12. Why should random numbers use a seed?

13. What is the difference between a Series and a DataFrame?

14. How do .loc and .iloc differ?

15. How do you change selected rows correctly?

16. Name four ways to treat missing values.

17. Explain split, apply, combine.

18. What is the difference between agg and transform?

19. Name the four kinds of merge.

20. Which chart shows a distribution? Which shows a relation?

21. What is the difference between regression and classification?

22. What is the difference between a parameter and a hyperparameter?

23. Why do we split the data?

24. What does stratify do?

25. Give three examples of data leakage.

26. When is fit_transform() wrong?

27. Which models need scaled features?

28. Why is a baseline necessary?

29. When is accuracy misleading?

30. Explain precision and recall with an example.

31. What do MAE, RMSE, and R² tell you?

32. How does cross-validation work?

33. How do you recognise overfitting?

34. What does a Pipeline prevent?

35. Why is loading an unknown model file dangerous?
```

---

# 🏋️ 35. Practice Problems

```text
1. Without a loop: normalize every ROW of a matrix so that it sums to 1.
2. Without a loop: replace negative values by 0 and count them.
3. With pandas: find the best-selling product in each city.
4. Write accuracy, precision, and recall yourself with NumPy.
5. Find the error:

   scaler = StandardScaler()
   X = scaler.fit_transform(X)
   X_train, X_test = train_test_split(X)
```

### Solutions

```python
import numpy as np
import pandas as pd

# 1. keepdims makes the shapes (2, 2) and (2, 1) compatible.
matrix = np.array([[1.0, 3.0], [2.0, 2.0]])
print(matrix / matrix.sum(axis=1, keepdims=True))

# 2. Count first, then clip.
values = np.array([3, -1, 0, -7])
print((values < 0).sum(), values.clip(min=0))

# 3. idxmax gives the row label of the highest amount per group.
sales = pd.DataFrame({
    "city": ["Dhaka", "Dhaka", "Sylhet", "Sylhet"],
    "product": ["tea", "rice", "tea", "rice"],
    "amount": [5, 9, 8, 2],
})
best = sales.loc[sales.groupby("city")["amount"].idxmax()]
print(dict(zip(best["city"], best["product"])))


# 4. Every metric is a count of matching positions.
def metrics(actual, predicted):
    actual, predicted = np.asarray(actual), np.asarray(predicted)
    true_positive = ((actual == 1) & (predicted == 1)).sum()
    return {
        "accuracy": float((actual == predicted).mean()),
        "precision": float(true_positive / (predicted == 1).sum()),
        "recall": float(true_positive / (actual == 1).sum()),
    }


print(metrics([1, 1, 0, 0], [1, 0, 0, 0]))

# 5. Data leakage: the scaler learned from the test rows. Split first,
#    or put the scaler into a pipeline.
```

Output:

```text
[[0.25 0.75]
 [0.5  0.5 ]]
2 [3 0 0 0]
{'Dhaka': 'rice', 'Sylhet': 'tea'}
{'accuracy': 0.75, 'precision': 1.0, 'recall': 0.5}
```

---

# ⚡ 36. Quick Revision

```text
NDARRAY
→ Fast array of one type

SHAPE
→ Length of every dimension

VIEW
→ Shares memory

BROADCASTING
→ Stretch length-1 dimensions

AXIS
→ The dimension that disappears

@
→ Matrix multiplication

DATAFRAME
→ Labelled table

GROUPBY
→ Split, apply, combine

SPLIT
→ Before any learning

LEAKAGE
→ Information that should be unknown

PIPELINE
→ Preprocessing + model together

PRECISION
→ Correct alarms

RECALL
→ Found cases

OVERFITTING
→ Memorized, not learned

CROSS-VALIDATION
→ Several splits, one average

JOBLIB
→ Save the whole pipeline
```

---

# 🧠 37. Final Mental Model

```text
NumPy ──→ numbers in arrays
   ↓
pandas ─→ labelled, clean tables
   ↓
Matplotlib → see the data
   ↓
scikit-learn
   │
   ├── split ──→ test set is locked away
   ├── pipeline: preprocess → model
   ├── cross-validation → choose
   └── test once → honest result
   ↓
joblib → API or batch job → monitoring → retrain
```

---

# ✅ 38. Chapter Completion Checklist

```text
NUMPY
☐ Arrays and dtypes
☐ Shapes
☐ Boolean masks
☐ Views vs copies
☐ Vectorization
☐ Broadcasting
☐ Axis
☐ Matrix multiplication
☐ Seeds

PANDAS
☐ Series and DataFrame
☐ loc and iloc
☐ Filtering
☐ Missing values
☐ groupby
☐ merge and concat

VISUALIZATION
☐ fig, ax
☐ Choosing a chart
☐ Labels and units

MACHINE LEARNING
☐ fit, predict, transform
☐ Train / test split
☐ Data leakage
☐ Scaling and encoding
☐ Baseline
☐ Metrics
☐ Cross-validation
☐ Overfitting
☐ Pipeline
☐ Tuning
☐ Serialization
☐ Reproducibility

REVISION
☐ I solved the practice problems.
☐ I can answer the 35 self-test questions.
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
20. Professional Python Project Structure
```

> **Detailed learning:** `19_AI_ML_Python.md`
>
> **Next revision:** `19_Revision_AI_ML_Python.md`
>
> **Next chapter:** `20_Project_Structure.md`

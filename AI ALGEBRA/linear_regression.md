# Linear Regression Weight Updates Guide

Great — **for linear regression**, weight-update is *much simpler* than for a neural network.

Below is the **cleanest possible explanation** of how to update weights for linear regression.

---

## ✅ **Linear Regression Model**

If you have inputs:

$$x_1, x_2, \dots, x_n$$

**Prediction:**

$$\hat{y} = w_1 x_1 + w_2 x_2 + \dots + w_n x_n + b$$

**Loss (Mean Squared Error):**

$$L = \frac{1}{2}(\hat{y} - y)^2$$

---

## ✅ **Gradient Descent Update Formula**

### For each weight ($w_i$):

$$\frac{\partial L}{\partial w_i} = (\hat{y} - y)x_i$$

### For bias:

$$\frac{\partial L}{\partial b} = (\hat{y} - y)$$

### Update rule:

$$w_i \leftarrow w_i - \eta (\hat{y} - y)x_i$$

$$b \leftarrow b - \eta (\hat{y} - y)$$

Where:

* $\eta$ = learning rate
* $(\hat{y} - y)$ = prediction error

---

## 🎯 Example With Two Inputs

Your model:

$$\hat{y} = w_1 x_1 + w_2 x_2 + b$$

**Gradients:**

$$\frac{\partial L}{\partial w_1} = (\hat{y}-y)x_1$$

$$\frac{\partial L}{\partial w_2} = (\hat{y}-y)x_2$$

$$\frac{\partial L}{\partial b} = (\hat{y}-y)$$

**Update:**

$$w_1 \leftarrow w_1 - \eta(\hat{y}-y)x_1$$

$$w_2 \leftarrow w_2 - \eta(\hat{y}-y)x_2$$

$$b \leftarrow b - \eta(\hat{y}-y)$$

---

## 📌 Why It's So Much Simpler Than Neural Networks

Because:

* **No hidden layers**
* **No activation functions**
* **The loss depends directly on the weights**

So backpropagation reduces to simple partial derivatives.

---

## 📦 Matrix Form Solution (Closed Form)

If you prefer a non-gradient solution, use the **normal equation**:

$$\theta = (X^T X)^{-1}X^T y$$

Where:
* $\theta$ = weight vector (all weights + bias)
* $X$ = input matrix (with bias column of 1s)
* $y$ = target vector

This gives the **optimal weights directly** without iteration!

---

## ⚡ Key Takeaways

| Aspect | Linear Regression |
|--------|-------------------|
| **Gradient Formula** | $\frac{\partial L}{\partial w_i} = (\hat{y} - y)x_i$ |
| **Update Rule** | $w_i \leftarrow w_i - \eta (\hat{y} - y)x_i$ |
| **Complexity** | $O(n)$ per update (n = features) |
| **Closed Form** | $\theta = (X^T X)^{-1}X^T y$ |
| **Convergence** | Guaranteed (convex optimization) |

---

## 🔧 Implementation Steps

1. **Initialize** weights $w$ and bias $b$ to 0 or small random values
2. **For each training sample** $(x, y)$:
   - Compute prediction: $\hat{y} = w_1 x_1 + w_2 x_2 + \dots + b$
   - Calculate error: $\text{error} = \hat{y} - y$
   - Update each weight: $w_i := w_i - \eta \cdot \text{error} \cdot x_i$
   - Update bias: $b := b - \eta \cdot \text{error}$
3. **Repeat** until convergence

---

## 💡 Why Gradient Descent vs Closed Form?

| Method | Pros | Cons |
|--------|------|------|
| **Gradient Descent** | Works with large data, extensible to neural networks | Needs tuning learning rate $\eta$ |
| **Closed Form** | Finds optimal solution instantly | Requires matrix inversion, fails with huge data |

**Use closed form** when data fits in memory. **Use gradient descent** for big data or when extending to deep learning.

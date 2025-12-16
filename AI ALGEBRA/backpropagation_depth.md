# Backpropagation Across Network Depths

A complete comparison of how weight updates scale from **linear regression** to **deep neural networks**.

---

## 📊 The Universal Pattern

The key insight: **The backpropagation algorithm stays the same** — only the number of layers changes.

Every network follows:

$$\text{Compute Loss} \rightarrow \text{Backprop Errors} \rightarrow \text{Update Weights}$$

The depth only adds **more backward passes**.

---

## Linear Regression (No Hidden Layers)

### Forward Pass

$$\hat{y} = w^\top x + b$$

### Error

$$\delta = \hat{y} - y$$

### Weight Update

$$w \leftarrow w - \eta(\delta x)$$

**Simplicity:** Direct connection from input to output.

---

## Neural Net with 1 Hidden Layer

### Forward Pass (Pre-activations)

$$z^{(1)}_j = \sum_i w^{(1)}_{ji}x_i + b^{(1)}_j$$

### Activation

$$h^{(1)} = a(z^{(1)})$$

(where $a(\cdot)$ is typically ReLU, tanh, or sigmoid)

### Output

$$\hat{y} = (w^{(2)})^\top h^{(1)} + b^{(2)}$$

### Backpropagation

**Output error:**
$$\delta^{(2)} = \hat{y} - y$$

**Hidden layer error:**
$$\delta^{(1)} = (w^{(2)}\delta^{(2)}) \odot a'(z^{(1)})$$

where $\odot$ is element-wise multiplication and $a'(z^{(1)})$ is the derivative of the activation.

### Weight Gradients

- Layer 2: $\frac{\partial L}{\partial w^{(2)}} = \delta^{(2)} h^{(1)}_j$
- Layer 1: $\frac{\partial L}{\partial w^{(1)}} = \delta^{(1)} x_i$

### Updates

$$w^{(2)} \leftarrow w^{(2)} - \eta \delta^{(2)} h^{(1)}$$

$$w^{(1)} \leftarrow w^{(1)} - \eta \delta^{(1)} x$$

**Key Pattern:** Error propagates backward through the weight matrix transpose.

---

## Neural Net with 2 Hidden Layers

### Forward Pass

$$z^{(1)}_j = \sum_i w^{(1)}_{ji}x_i + b^{(1)}_j$$

$$h^{(1)} = a(z^{(1)})$$

$$z^{(2)}_k = \sum_j w^{(2)}_{kj}h^{(1)}_j + b^{(2)}_k$$

$$h^{(2)} = a(z^{(2)})$$

$$\hat{y} = (w^{(3)})^\top h^{(2)} + b^{(3)}$$

### Backpropagation

**Output error:**
$$\delta^{(3)} = \hat{y} - y$$

**Layer 2 error:**
$$\delta^{(2)} = (W^{(3)})^\top \delta^{(3)} \odot a'(z^{(2)})$$

**Layer 1 error:**
$$\delta^{(1)} = (W^{(2)})^\top \delta^{(2)} \odot a'(z^{(1)})$$

### Weight Gradients

- Layer 3: $\delta^{(3)} h^{(2)}$
- Layer 2: $\delta^{(2)} h^{(1)}$
- Layer 1: $\delta^{(1)} x$

**Observation:** Same pattern as 1 hidden layer, just repeated twice.

---

## Neural Net with 3 Hidden Layers

### Forward Pass

$$z^{(1)} = W^{(1)}x + b^{(1)}; \quad h^{(1)} = a(z^{(1)})$$

$$z^{(2)} = W^{(2)}h^{(1)} + b^{(2)}; \quad h^{(2)} = a(z^{(2)})$$

$$z^{(3)} = W^{(3)}h^{(2)} + b^{(3)}; \quad h^{(3)} = a(z^{(3)})$$

$$\hat{y} = (w^{(4)})^\top h^{(3)} + b^{(4)}$$

### Backpropagation

**Output error:**
$$\delta^{(4)} = \hat{y} - y$$

**Layer 3 error:**
$$\delta^{(3)} = (W^{(4)})^\top \delta^{(4)} \odot a'(z^{(3)})$$

**Layer 2 error:**
$$\delta^{(2)} = (W^{(3)})^\top \delta^{(3)} \odot a'(z^{(2)})$$

**Layer 1 error:**
$$\delta^{(1)} = (W^{(2)})^\top \delta^{(2)} \odot a'(z^{(1)})$$

### Weight Gradients

- Layer 4: $\delta^{(4)} h^{(3)}$
- Layer 3: $\delta^{(3)} h^{(2)}$
- Layer 2: $\delta^{(2)} h^{(1)}$
- Layer 1: $\delta^{(1)} x$

### Updates (Gradient Descent)

$$w^{(\ell)} \leftarrow w^{(\ell)} - \eta \nabla w^{(\ell)}$$

**The update rule NEVER changes** — only the depth changes.

---

## 🎯 The Universal Backpropagation Pattern

Regardless of network depth:

1. **Forward Pass:** Compute all activations $h^{(\ell)}$ layer by layer
2. **Output Error:** $\delta^{(L)} = \hat{y} - y$ (where $L$ is last layer)
3. **Backprop:** For each layer $\ell$ going backward:
   $$\delta^{(\ell)} = (W^{(\ell+1)})^\top \delta^{(\ell+1)} \odot a'(z^{(\ell)})$$
4. **Gradient:** For each weight matrix:
   $$\frac{\partial L}{\partial W^{(\ell)}} = \delta^{(\ell)} (a^{(\ell-1)})^\top$$
5. **Update:** 
   $$W^{(\ell)} \leftarrow W^{(\ell)} - \eta \frac{\partial L}{\partial W^{(\ell)}}$$

---

## 📋 Comparison Table

| Aspect | Linear Regression | 1 Hidden Layer | 2 Hidden Layers | 3 Hidden Layers |
|--------|-------------------|----------------|-----------------|-----------------|
| **Hidden Layers** | ❌ None | 1 | 2 | 3 |
| **Computation Depth** | 1 step | 2 steps | 3 steps | 4 steps |
| **Backprop Steps** | 1 | 2 | 3 | 4 |
| **Forward Complexity** | $O(n)$ | $O(n \cdot h_1 + h_1)$ | $O(n \cdot h_1 + h_1 \cdot h_2 + h_2)$ | $O(n \cdot h_1 + h_1 \cdot h_2 + h_2 \cdot h_3 + h_3)$ |
| **Expressiveness** | Linear only | Non-linear | More non-linear | Even more |
| **Vanishing Gradient** | N/A | Possible | More likely | Very likely |
| **Training Difficulty** | ✅ Easy | Medium | Hard | Very hard |

---

## ⚡ Key Insights

### 1. **The Rule Stays The Same**

Whether it's linear regression or a 10-layer network:

$$w \leftarrow w - \eta \cdot (\text{error}) \cdot (\text{input to that layer})$$

### 2. **Error Propagates Backward**

Each layer's error depends on:
- The **error from the next layer** (backward)
- The **weights connecting to the next layer** (transposed)
- The **derivative of the activation function**

### 3. **Depth Adds Expressiveness but Complexity**

- **More layers** = can learn more complex patterns
- **But** vanishing gradient becomes a problem
- Solutions: ReLU, batch normalization, careful initialization

### 4. **Gradient Descent is Universal**

The learning rule:

$$w \leftarrow w - \eta \nabla_w L$$

works for **any depth** — no modification needed!

---

## 💡 Why This Matters

Understanding this pattern helps you:

1. **Design networks** without memorizing formulas
2. **Debug training issues** (vanishing gradients, dead ReLUs, etc.)
3. **Extend to new architectures** (CNNs, RNNs, Transformers all use the same principle)
4. **Implement backpropagation** from scratch

---

## 🔧 Implementation Pseudocode

```
Algorithm: Backpropagation (for any depth)

FORWARD PASS:
  for each layer ℓ = 1 to L:
    z^(ℓ) = W^(ℓ) * a^(ℓ-1) + b^(ℓ)
    a^(ℓ) = activation(z^(ℓ))
  
  ŷ = output_layer(a^(L))
  
BACKWARD PASS:
  δ^(L) = ŷ - y                    // output error
  
  for each layer ℓ = L-1 down to 1:
    δ^(ℓ) = (W^(ℓ+1))^T δ^(ℓ+1) ⊙ a'(z^(ℓ))
    
GRADIENT COMPUTATION:
  for each layer ℓ = 1 to L:
    ∇W^(ℓ) = δ^(ℓ) * (a^(ℓ-1))^T
    ∇b^(ℓ) = δ^(ℓ)
    
WEIGHT UPDATE:
  for each layer ℓ = 1 to L:
    W^(ℓ) ← W^(ℓ) - η * ∇W^(ℓ)
    b^(ℓ) ← b^(ℓ) - η * ∇b^(ℓ)
```

---

## Summary

| Network Type | Core Formula | Gradient Update |
|--------------|--------------|-----------------|
| **Linear Regression** | $\hat{y} = w^\top x + b$ | $w \leftarrow w - \eta(\hat{y} - y)x$ |
| **1 Hidden Layer** | $\hat{y} = w^{(2)} a(w^{(1)} x)$ | Backprop error once |
| **2 Hidden Layers** | $\hat{y} = w^{(3)} a(w^{(2)} a(w^{(1)} x))$ | Backprop error twice |
| **N Hidden Layers** | $\hat{y} = w^{(N+1)} a(\cdots a(w^{(1)} x))$ | Backprop error N times |

**The pattern is always the same** — depth just means more repetitions of the same algorithm.

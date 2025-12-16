```mermaid
  
    flowchart LR

    subgraph INPUT["Input Tokens (Embeddings)"]
        X1["x₁"]
        X2["x₂"]
        X3["x₃"]
    end

    %% Linear projections
    X1 --> Q1["q₁ = W_Q x₁"]
    X1 --> K1["k₁ = W_K x₁"]
    X1 --> V1["v₁ = W_V x₁"]

    X2 --> Q2["q₂ = W_Q x₂"]
    X2 --> K2["k₂ = W_K x₂"]
    X2 --> V2["v₂ = W_V x₂"]

    X3 --> Q3["q₃ = W_Q x₃"]
    X3 --> K3["k₃ = W_K x₃"]
    X3 --> V3["v₃ = W_V x₃"]

    subgraph ATT["Self-Attention"]
        direction TB
        A1["e₁j = q₁·kⱼ"] --> SM1["α₁j = softmax(e₁j)"]
        A2["e₂j = q₂·kⱼ"] --> SM2["α₂j = softmax(e₂j)"]
        A3["e₃j = q₃·kⱼ"] --> SM3["α₃j = softmax(e₃j)"]
    end

    %% Attention outputs
    SM1 --> O1["y₁ = Σ α₁j vⱼ"]
    SM2 --> O2["y₂ = Σ α₂j vⱼ"]
    SM3 --> O3["y₃ = Σ α₃j vⱼ"]

    %% Output projection
    O1 --> P1["ŷ₁ = W_O y₁ + b_O"]
    O2 --> P2["ŷ₂ = W_O y₂ + b_O"]
    O3 --> P3["ŷ₃ = W_O y₃ + b_O"]

```

# Week 8 – Scaled Dot-Product Attention and Multi-Head Attention Using PyTorch

## Aim
To implement Scaled Dot-Product Attention and Multi-Head Attention from scratch using PyTorch and understand how attention mechanisms work in Transformer models.

## Tools and Technologies
- Python
- PyTorch
- VS Code

## Project Structure

```text
week8/
│
├── main.py
└── requirements.txt
```

## Implementation

### 1. Scaled Dot-Product Attention
- Created Query (Q), Key (K), and Value (V) tensors.
- Calculated attention scores using matrix multiplication.
- Scaled the scores by dividing them by the square root of the key dimension.
- Applied a causal mask when required.
- Used Softmax to calculate attention weights.
- Multiplied attention weights with the Value tensor to get the output.

### 2. Multi-Head Attention
- Created a `MultiHeadAttention` class using PyTorch's `nn.Module`.
- Generated Query, Key, and Value using linear layers.
- Split the input into multiple attention heads.
- Applied Scaled Dot-Product Attention to each head.
- Combined the attention heads.
- Applied the final output projection.

## Requirements

The `requirements.txt` file contains:

```text
torch
```

## Steps to Execute

1. Create a folder named `week8`.
2. Open the folder in VS Code.
3. Create `main.py` and paste the practical code.
4. Create `requirements.txt` and add `torch`.
5. Open the terminal in the project folder.
6. Install the required library:

```bash
python -m pip install -r requirements.txt
```

7. Run the program:

```bash
python main.py
```

## Expected Output

The program displays:

- Query, Key, and Value tensor shapes.
- Scaled Dot-Product Attention weights.
- Attention output and its shape.
- Number of attention heads.
- Multi-Head Attention weights shape.
- Multi-Head Attention output and its shape.

Expected tensor shapes:

| Description | Shape |
|---|---|
| Query | (1, 3, 4) |
| Key | (1, 3, 4) |
| Value | (1, 3, 4) |
| Scaled Attention Output | (1, 3, 4) |
| Input Embeddings | (1, 3, 8) |
| Multi-Head Attention Weights | (1, 2, 3, 3) |
| Multi-Head Attention Output | (1, 3, 8) |

*Note: Numerical values may differ because the program uses randomly generated tensors.*

## Conclusion

In this practical, I implemented Scaled Dot-Product Attention and Multi-Head Attention using PyTorch. I understood how Query, Key, and Value tensors are used to calculate attention weights and how multiple attention heads are combined to produce the final output.

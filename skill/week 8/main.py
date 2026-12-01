import math
import torch
import torch.nn as nn


def scaled_dot_product_attention(q, k, v, causal=False):
    scores = torch.matmul(q, k.transpose(-2, -1))
    d_k = q.size(-1)
    scores = scores / math.sqrt(d_k)

    if causal:
        seq_len = q.size(-2)
        mask = torch.triu(
            torch.ones(seq_len, seq_len, device=q.device),
            diagonal=1
        ).bool()
        scores = scores.masked_fill(mask, float("-inf"))

    attention_weights = torch.softmax(scores, dim=-1)
    output = torch.matmul(attention_weights, v)
    return output, attention_weights


class MultiHeadAttention(nn.Module):
    def __init__(self, embed_dim, num_heads):
        super().__init__()
        assert embed_dim % num_heads == 0
        self.embed_dim = embed_dim
        self.num_heads = num_heads
        self.head_dim = embed_dim // num_heads

        self.w_q = nn.Linear(embed_dim, embed_dim)
        self.w_k = nn.Linear(embed_dim, embed_dim)
        self.w_v = nn.Linear(embed_dim, embed_dim)
        self.w_o = nn.Linear(embed_dim, embed_dim)

    def forward(self, x, causal=False):
        batch_size, seq_len, _ = x.shape

        q = self.w_q(x).view(batch_size, seq_len, self.num_heads, self.head_dim).transpose(1, 2)
        k = self.w_k(x).view(batch_size, seq_len, self.num_heads, self.head_dim).transpose(1, 2)
        v = self.w_v(x).view(batch_size, seq_len, self.num_heads, self.head_dim).transpose(1, 2)

        attention_output, attention_weights = scaled_dot_product_attention(q, k, v, causal)

        attention_output = attention_output.transpose(1, 2).contiguous().view(
            batch_size, seq_len, self.embed_dim
        )
        output = self.w_o(attention_output)
        return output, attention_weights


q = torch.randn(1, 3, 4)
k = torch.randn(1, 3, 4)
v = torch.randn(1, 3, 4)

output, weights = scaled_dot_product_attention(q, k, v)
print("Scaled Dot-Product Attention")
print("--------------------------------")
print("Query Shape:", q.shape)
print("Key Shape:", k.shape)
print("Value Shape:", v.shape)
print("\nAttention Weights:")
print(weights)
print("\nAttention Output:")
print(output)
print("\nOutput Shape:", output.shape)

print("\n\nMulti-Head Attention")
print("--------------------------------")
embed_dim = 8
num_heads = 2
x = torch.randn(1, 3, embed_dim)

mha = MultiHeadAttention(embed_dim, num_heads)
mha_output, mha_weights = mha(x)
print("Input Shape:", x.shape)
print("Number of Heads:", num_heads)
print("Attention Weights Shape:", mha_weights.shape)
print("\nMulti-Head Attention Output:")
print(mha_output)
print("\nOutput Shape:", mha_output.shape)
# Week 9 – BERT vs GPT-2: Attention Visualization

## Aim
To visualize and compare the actual self-attention weights of BERT and GPT-2 using pretrained Transformer models.

## Objectives
- Understand bidirectional and causal self-attention.
- Extract attention matrices from pretrained models.
- Compare tokenization and attention tensor shapes.
- Visualize attention weights using heatmaps.

## Technologies Used
- Python and Jupyter Notebook
- PyTorch
- Hugging Face Transformers
- Matplotlib
- Seaborn

## Model Comparison

| Feature | BERT | GPT-2 |
| --- | --- | --- |
| Pretrained model | `bert-base-uncased` | `gpt2` |
| Architecture | Encoder-only | Decoder-only |
| Attention | Bidirectional | Causal |
| Context | Tokens on both sides | Current and previous tokens |
| Attention heads | 12 | 12 |

## Methodology
1. Accept an input sentence from the user.
2. Load both pretrained models and their tokenizers using `AutoModel` and `AutoTokenizer`.
3. Enable eager attention to retrieve attention matrices.
4. Tokenize the sentence and perform inference using `torch.no_grad()` in evaluation mode.
5. Extract the attention weights from the final layer (`LAYER_INDEX = -1`).
6. Select the first attention head (`HEAD_INDEX = 0`).
7. Display the tokens, attention tensor shapes and annotated heatmaps.
8. Compare bidirectional and causal attention patterns.

## Experimental Results

**Input sentence:** `A cat likes to have`

**BERT tokens:**
```text
['[CLS]', 'a', 'cat', 'likes', 'to', 'have', '[SEP]']
```

**GPT-2 tokens:**
```text
['A', 'Ġcat', 'Ġlikes', 'Ġto', 'Ġhave']
```

| Model | Attention tensor shape | Number of tokens |
| --- | --- | --- |
| BERT | (12, 7, 7) | 7 |
| GPT-2 | (12, 5, 5) | 5 |

The tensor dimensions represent the number of attention heads, query tokens and key tokens, respectively. BERT adds special tokens, while GPT-2 uses a different tokenization scheme.

## Attention Heatmaps
The notebook generates two heatmaps showing actual post-softmax attention weights between 0 and 1.

- **X-axis:** Key tokens (tokens being attended to).
- **Y-axis:** Query tokens (tokens doing the attending).
- **BERT:** Tokens can attend to both preceding and following tokens.
- **GPT-2:** Future tokens are masked, producing a lower-triangular attention pattern.
- Each attention row sums to approximately 1 before display rounding.
- Different attention heads can learn different patterns.

## Installation

```bash
pip install torch transformers matplotlib seaborn jupyter
```

## How to Run
1. Open `Week 9.ipynb` in Jupyter Notebook, Google Colab or VS Code with Jupyter support.
2. Run the installation cell and then the main code cell.
3. Enter a non-empty sentence when prompted.
4. Observe the token lists, tensor shapes and attention heatmaps.

Internet access is normally required on the first run to download pretrained models.

**Known limitation:** `DEFAULT_SENTENCE` is referenced but not defined in the notebook. Enter a non-empty sentence or define `DEFAULT_SENTENCE = "A cat likes to have"` before running the main program.

## Result and Conclusion
The notebook's recorded execution produced attention tensors and heatmap outputs for both models. The experiment demonstrates the difference between BERT's bidirectional attention and GPT-2's causal attention, as well as the effect of different tokenization schemes on attention matrix dimensions.

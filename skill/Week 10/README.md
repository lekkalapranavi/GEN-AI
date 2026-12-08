# Week 10 – Transformer Architecture Comparison and Attention Visualization

## Aim

To visualize attention mechanisms in BERT and GPT-2 and compare the performance of BERT, GPT-2 and FLAN-T5 on different Natural Language Processing (NLP) tasks.

## Objectives

- Understand encoder-only, decoder-only and encoder-decoder architectures.
- Visualize actual attention weights using heatmaps.
- Compare bidirectional and causal attention mechanisms.
- Perform masked word prediction, sentence continuation and text summarization.

## Technologies Used

- Python
- PyTorch
- Hugging Face Transformers
- Matplotlib
- Seaborn
- Jupyter Notebook / Google Colab

## Models Used

| Model | Architecture | Main application |
|---|---|---|
| BERT (`bert-base-uncased`) | Encoder-only | Context understanding and masked word prediction |
| GPT-2 (`gpt2`) | Decoder-only | Autoregressive text generation |
| FLAN-T5 (`google/flan-t5-small`) | Encoder-decoder | Instruction-based text generation |

## Experiment 1: Attention Visualization

The pretrained BERT and GPT-2 models are used to extract actual post-softmax attention weights. Heatmaps display the attention patterns of head 0 in the final Transformer layer.

**Input:** `the student is learning ai`

| Model | Attention tensor shape | Attention type |
|---|---|---|
| BERT | (12, 7, 7) | Bidirectional |
| GPT-2 | (12, 6, 6) | Causal |

### Observations

- BERT can attend to tokens on both sides.
- GPT-2 can attend only to previous tokens and the current token.
- Each attention row sums to approximately 1.
- Different attention heads can learn different patterns.
- The models use different tokenization methods.

## Experiment 2: Transformer Model Comparison

### Task A: Fill in the Missing Word

**Input:** The student studied hard for the ____.

BERT predicted `exam` as the highest-scoring masked word, with a score of 0.1257. GPT-2 generated a sentence continuation, while FLAN-T5 returned `student`.

### Task B: Sentence Continuation

**Input:** Artificial Intelligence is transforming education because

GPT-2 generated an extended continuation, while FLAN-T5 produced a shorter response. Standard BERT is not designed for open-ended text generation.

### Task C: Text Summarization

GPT-2 and FLAN-T5 were given a paragraph about AI in education. GPT-2 produced repetitive text, while FLAN-T5 returned `Learn how to use artificial intelligence.` Neither output accurately captured all the main ideas of the source paragraph. Standard BERT was not used as a summarization generator.

## Installation

```bash
pip install torch transformers matplotlib seaborn sentencepiece notebook
```

## How to Run

1. Open `week_10.ipynb` in Jupyter Notebook, Google Colab or VS Code.
2. Install the required dependencies.
3. Run the notebook cells in order.
4. Enter a non-empty sentence when prompted.
5. Observe the attention heatmaps and model outputs.

An internet connection is required for the initial model downloads. The notebook references an undefined `DEFAULT_SENTENCE`, so enter a sentence rather than submitting an empty input.

## Result and Conclusion

The experiments demonstrate the differences between encoder-only, decoder-only and encoder-decoder Transformer architectures. BERT is suited to contextual understanding and masked word prediction, GPT-2 to text continuation, and FLAN-T5 to instruction-based generation. The attention heatmaps illustrate bidirectional and causal attention. The observed generation outputs also demonstrate that model responses may be inaccurate or repetitive. This is a qualitative classroom comparison, not a quantitative performance benchmark.

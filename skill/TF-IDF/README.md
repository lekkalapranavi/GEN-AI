# TF-IDF Vectorization

## Aim
To implement Term Frequency–Inverse Document Frequency (TF-IDF) using Python and convert text documents into numerical feature vectors.

## Objectives
- Understand TF-IDF and vocabulary extraction.
- Convert sample documents into numerical vectors using `TfidfVectorizer`.
- Display the TF-IDF matrix and individual document vectors.

## Technologies Used
- Python
- Jupyter Notebook
- scikit-learn
- NumPy

## Theory
TF-IDF measures the importance of a term in a document relative to a collection of documents.

- **Term Frequency (TF):** Number of occurrences of a term in a document.
- **Inverse Document Frequency (IDF):** Gives greater weight to terms that occur in fewer documents.
- **TF-IDF:** TF × IDF.

By default, scikit-learn uses smoothed IDF, `log((1 + N) / (1 + df)) + 1`, and L2 normalization, where N is the number of documents and df is the number containing the term.

## Sample Dataset
1. Machine learning is a branch of artificial intelligence
2. Deep learning uses neural networks
3. Artificial intelligence includes machine learning
4. Python is used for machine learning
5. Neural networks are useful in deep learning

## Implementation
1. Import `TfidfVectorizer` from scikit-learn.
2. Create five sample documents.
3. Initialize the vectorizer.
4. Apply `fit_transform()` to generate TF-IDF vectors.
5. Extract the vocabulary using `get_feature_names_out()`.
6. Display the matrix and each document vector using `toarray()`.

## Installation and Execution
Install the required packages:

```bash
python -m pip install numpy scikit-learn notebook
```

Launch Jupyter Notebook:

```bash
jupyter notebook
```

Open `TF_IDF.ipynb` and run the cells in order. The notebook's installation cell also lists sentence-transformers, rank-bm25 and faiss-cpu, but these are not used by the TF-IDF implementation and can be omitted.

## Experimental Results
The saved notebook output contains the following results:

| Parameter | Result |
|---|---|
| Number of documents | 5 |
| Vocabulary size | 18 |
| TF-IDF matrix shape | 5 × 18 |
| Features per document | 18 |

### Extracted Vocabulary

```text
are, artificial, branch, deep, for, in, includes, intelligence,
is, learning, machine, networks, neural, of, python, used, useful, uses
```

### Example TF-IDF Scores

| Term | Document 1 | Document 2 |
|---|---:|---:|
| learning | 0.221491 | 0.267219 |
| artificial | 0.375017 | 0 |
| branch | 0.464824 | 0 |
| neural | 0 | 0.452441 |
| uses | 0 | 0.560789 |

The term `learning` occurs in all five documents and receives a lower IDF than rarer terms. Terms absent from a document receive a zero score.

## Applications
- Information retrieval
- Keyword extraction
- Document classification
- Text similarity
- Natural language processing

## Repository Structure

```text
.
├── TF_IDF.ipynb
└── README.md
```

## Conclusion
The experiment demonstrates how TF-IDF converts unstructured text into numerical feature vectors. Five documents were represented using 18 vocabulary terms, producing a 5 × 18 matrix suitable for further text-processing tasks.

The reported results are based on the notebook's saved outputs rather than a new execution.

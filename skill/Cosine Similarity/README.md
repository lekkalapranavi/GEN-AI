# Cosine Similarity Using TF-IDF

## Aim
To calculate the similarity between a user search query and a collection of documents using TF-IDF vectorization and cosine similarity, and identify the most relevant document.

## Technologies Used
- Python
- Jupyter Notebook
- scikit-learn (`TfidfVectorizer`, `cosine_similarity`)

## Theory
TF-IDF (Term Frequency–Inverse Document Frequency) represents text as numerical vectors by weighting terms according to their frequency and rarity across documents.

Cosine similarity measures the similarity between two vectors based on their direction.

$$
\operatorname{cosine}(A,B)=\frac{A\cdot B}{\|A\|\|B\|}
$$

For nonnegative TF-IDF vectors, scores range from 0 to 1. Higher scores indicate greater similarity in weighted vocabulary.

## Implementation
1. Create five sample documents.
2. Accept a search query from the user.
3. Fit `TfidfVectorizer` on the documents and transform them into vectors.
4. Transform the query using the same fitted vectorizer.
5. Calculate cosine similarity between the query and each document.
6. Display similarity scores to four decimal places.
7. Use `argmax()` to identify the highest-scoring document.

## Sample Input
```text
i want to learn python programming
```

## Experimental Results

| Document | Text | Similarity score |
|---|---|---:|
| 1 | Python is used for machine learning | 0.2633 |
| 2 | Java is used for application development | 0.0000 |
| 3 | Deep learning uses neural networks | 0.0000 |
| 4 | Python supports artificial intelligence | 0.2651 |
| 5 | Machine learning algorithms learn from data | 0.3446 |

**Most Relevant Document (according to the saved output):**
```text
Machine learning algorithms learn from data
```

The scores above are transcribed from the notebook's saved output, not independently reproduced.

## Installation and Execution

Install the required packages:

```bash
python -m pip install scikit-learn notebook
```

Start Jupyter:

```bash
jupyter notebook
```

Open `Cosine_Similarity.ipynb`, run the code cell, and enter a search query when prompted.

## Applications
- Document retrieval
- Search engines
- Text similarity analysis
- Information retrieval

## Limitations
- TF-IDF measures weighted word overlap rather than semantic understanding.
- Words outside the fitted vocabulary are ignored.
- If every similarity score is zero, `argmax()` still returns the first document; the notebook does not handle this case separately.

## Conclusion
The notebook demonstrates a basic document retrieval system using TF-IDF and cosine similarity. It ranks documents by their similarity to a user query and selects the highest-scoring document.

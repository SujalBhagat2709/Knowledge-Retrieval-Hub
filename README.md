# Knowledge Retrieval Hub

## Overview

Knowledge Retrieval Hub is a terminal-based Python application that stores, indexes, and retrieves documents using an inverted index.

It allows users to add documents, search using keywords, rank results by relevance, update or delete documents, and maintain a persistent knowledge base using JSON.

The project demonstrates the core concepts behind search engines and Retrieval-Augmented Generation (RAG) systems.

---

## Features

- Add Documents
- Automatic Keyword Indexing
- Keyword Search
- Relevance Ranking
- View Documents
- Update Documents
- Delete Documents
- Knowledge Statistics
- JSON Storage

---

## Project Structure

knowledge-retrieval-hub/

├── knowledge_retrieval.py

├── retrieval_hub.py

├── README.md

└── .gitignore

---

## Requirements

Python 3.x

No external libraries required.

---

## Run

```bash
python retrieval_hub.py
```

---

## Menu

```
1. Add Document

2. View All Documents

3. View Document

4. Search Documents

5. Update Document

6. Delete Document

7. Statistics

8. Exit
```

---

## Example

Document

```
Python Basics
```

Content

```
Python is an interpreted programming language.

It supports object-oriented programming.

Python is widely used in AI and Data Science.
```

---

Search

```
python ai
```

Output

```
Python Basics

Relevance Score : 2
```

---

Knowledge Statistics

```
Documents : 12

Indexed Words : 436

Total Words : 2948

Average Words : 245.67
```

---

## Generated File

knowledge_base.json

Example

```json
[
    {
        "id": 1,
        "title": "Python Basics",
        "content": "Python is an interpreted programming language."
    },
    {
        "id": 2,
        "title": "Machine Learning",
        "content": "Machine learning allows computers to learn from data."
    }
]
```

---

## Applications

- Knowledge Base
- Search Engine
- Document Retrieval
- FAQ Search
- AI Retrieval Layer
- Internal Documentation Search
- Learning Resource Search

---

## Future Improvements

- TF-IDF Ranking
- BM25 Ranking
- Phrase Search
- Boolean Search
- Fuzzy Search
- Stop Word Removal
- Stemming
- Synonym Matching
- Semantic Search
- PDF Import
- Markdown Support
- AI Answer Generation

---

## License

MIT License
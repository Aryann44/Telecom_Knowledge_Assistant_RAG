# RAG Concepts

Retrieval-Augmented Generation (RAG) combines document retrieval with a language model's generation step. A typical pipeline loads documents, splits them into chunks, indexes chunks, retrieves relevant chunks for a question, and supplies those chunks as context to a model.

This project demonstrates the retrieval stage with a lightweight lexical scoring method (term frequency and inverse-document-frequency style weighting). It intentionally does not call a model or create embeddings. It returns retrieved excerpts and their source names so the results can be inspected. A model-based answer-generation stage could be added later, subject to approved model access, privacy, and security requirements.

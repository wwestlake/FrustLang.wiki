# AI Architecture: LiteSemRAG

To power the Frust IDE AI Assistant, we use a custom **LiteSemRAG + ISD (Information Space Design)** architecture. 

## The Problem
Standard Retrieval-Augmented Generation (RAG) often relies on blindly chunking text and using vector distance. This destroys the structural hierarchy of a programming language and blows up token limits with irrelevant context.

## The Solution
We encode the language into a native Graph Database using SQLite.

1. **Ingestion (`tools/rag/litesemrag_builder.py`)**
   - Parses the Markdown reference book into `CHAPTER` nodes.
   - Parses the `frate.json` and `.fr` files into `POD`, `STRUCT`, and `FUNCTION` nodes.
   - Links them via relational edges (`DEFINED_IN`, `EXPLAINS`).

2. **Retrieval (IDE Agent)**
   - When the user asks a question, the Agent identifies the target nodes (e.g., querying for `RingBuffer` or `frust_dsp`).
   - It extracts the exact semantic neighborhood from SQLite and feeds a highly precise, token-efficient prompt to the LLM backend.

## Deployment
The IDE connects to the SQLite graph either natively via a C++ SQLite wrapper or via a lightweight Python sidecar server.

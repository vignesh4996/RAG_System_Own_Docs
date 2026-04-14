# RAG System

This project implements a Retrieval-Augmented Generation (RAG) system using FAISS for vector storage and HuggingFace embeddings for text processing. The system is designed to ingest data, store it in a vector database, and retrieve relevant chunks to answer user queries using a language model.

## Project Structure

- `data/`
  - Contains the input data files (e.g., `sample.txt`) used for ingestion.
- `src/`
  - `app.py`: Main application script for querying the RAG system.
  - `ingest.py`: Script for ingesting data and storing it in the vector database.
- `vectorstore/`
  - Stores the FAISS index for vectorized data.
- `requirements.txt`
  - Lists the dependencies required for the project.

## Setup

1. Clone the repository:
   ```bash
   git clone <repository-url>
   cd RAG_SYSTEM_OWN_DOCUMENTS
   ```

2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

3. Set up environment variables:
   - Create a `.env` file in the root directory.
   - Add your `GROQ_API_KEY`:
     ```env
     GROQ_API_KEY=your_api_key_here
     ```

## Usage

### Data Ingestion

1. Place your text data in the `data/` directory (e.g., `sample.txt`).
2. Run the ingestion script to process and store the data in the vector database:
   ```bash
   python src/ingest.py
   ```

### Querying the RAG System

1. Use the `app.py` script to query the system:
   ```bash
   python src/app.py
   ```
2. The system retrieves relevant chunks from the vector database and generates a response using the language model.

## Dependencies

- `langchain_community`
- `HuggingFaceEmbeddings`
- `FAISS`
- `dotenv`

## Features

- **Data Ingestion**: Splits text data into chunks and stores embeddings in a FAISS vector database.
- **Query Processing**: Retrieves relevant chunks and generates responses using a language model.

## License

This project is licensed under the MIT License. See the LICENSE file for details.
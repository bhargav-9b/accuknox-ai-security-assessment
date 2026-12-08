# Assignment 2 – LLM and AI Fundamentals

## Q1. Self-Rating

| Skill | Rating |
|---|---|
| Large Language Models (LLM) | B |
| Deep Learning | B |
| Artificial Intelligence (AI) | B |
| Machine Learning (ML) | B |

**Rating explanation:**
- A – Can independently code and implement.
- B – Can work with guidance or supervision.
- C – Basic awareness or limited understanding.

## Q2. Explain the high-level architecture of an LLM-based chatbot.

An LLM-based chatbot consists of several components that work together to understand user queries and generate relevant responses.

1. **User Interface:** Users enter questions through a web or mobile application.
2. **Backend API:** Receives user requests and handles authentication, input validation, and request processing.
3. **Prompt Management:** Combines the user query with system instructions and conversation history.
4. **Retrieval and Tools:** An optional Retrieval-Augmented Generation (RAG) component retrieves relevant information from documents or a vector database. The chatbot can also use approved tools when required.
5. **LLM:** Processes the prompt and generates a response.
6. **Output Validation:** Checks the generated response before sending it back to the user.

Additional components such as logging, monitoring, access control, and secure data handling help maintain reliability and security.

Security measures such as prompt-injection protection, tool permission checks, and data-loss prevention can reduce risks associated with LLM applications.

## Q3. What is a vector database? Define a hypothetical problem, select one, and justify your choice.

A vector database is a database designed to store and search numerical representations of information called embeddings. These embeddings capture the semantic meaning of text, images, or other data. Vector databases support similarity searches, allowing applications to retrieve information based on meaning rather than exact keyword matches.

### Hypothetical Problem

Consider a company that has thousands of internal documents, including HR policies, technical documentation, employee guidelines, and project reports. Employees need a chatbot that can answer questions using these documents.

Searching manually through all documents would take time. A Retrieval-Augmented Generation (RAG) application with a vector database can help retrieve relevant information and provide contextual answers.

### My Choice: ChromaDB

I would choose ChromaDB for this prototype because:

1. It integrates with Python applications and supports embedding storage and similarity search.
2. It is suitable for developing and testing RAG applications without complex database infrastructure.
3. It supports metadata filtering to retrieve documents based on categories and other attributes.
4. It

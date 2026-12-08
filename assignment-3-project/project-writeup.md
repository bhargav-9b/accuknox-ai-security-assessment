# Assignment 3 – Project Write-up

## Project: Enterprise AI Data Analysis Agent

### Project Link
[Enterprise AI Data Analysis Agent – GitHub Repository](https://github.com/bhargav-9b/Enterprise-ai-data-agent)

## 1. Project Overview

The Enterprise AI Data Analysis Agent is a Python-based application designed to help users analyze structured sales data using natural-language questions.

The application uses FastAPI to expose API endpoints, SQLite and SQLAlchemy for database operations, Pandas for data processing, and Google's Gemini API for AI-powered question answering.

The goal of this project is to make sales data analysis easier by allowing users to ask questions and receive meaningful information without manually writing SQL queries.

## 2. Technologies Used

- Python
- FastAPI
- SQLite
- SQLAlchemy
- Pandas
- Google Gemini API
- REST APIs

## 3. High-Level Working Approach

The application follows a simple workflow:

1. Sales data is provided through a CSV file.
2. The application uses Python and Pandas to process the structured data.
3. SQLite stores the data, with SQLAlchemy supporting database interactions.
4. FastAPI exposes endpoints through which users can request sales information.
5. The Gemini integration helps process natural-language questions and connect them with relevant analysis operations.
6. The application returns the requested sales insights through API responses.

The application also includes local fallback logic for basic analysis when the external AI service is unavailable.

## 4. Challenges and Why the Project Is Difficult

One major challenge was integrating a Large Language Model with a backend application that works with structured data. The system needed to connect natural-language questions with relevant Python functions and database operations.

Another challenge was maintaining reliable data analysis. AI-generated responses should not replace actual calculations, so structured data processing and database operations are important for producing accurate results.

Handling external AI service failures was also challenging. The application needed fallback logic so that basic analysis could continue when the Gemini service was unavailable.

## 5. Security and Reliability Considerations

An AI-powered data analysis application should validate incoming requests and restrict access to sensitive information.

Important considerations include:

- Input validation and safe handling of user queries.
- Restricting database operations to approved functions.
- Protecting API credentials and environment variables.
- Avoiding exposure of sensitive information in generated responses.
- Handling external API failures and unexpected responses.
- Testing calculations and API behaviour with different inputs.

These considerations are important when developing AI applications that interact with databases and external services.

## 6. What I Learned

Through this project, I gained practical experience in integrating AI capabilities into a Python backend application. I improved my understanding of REST APIs, database operations, structured data processing, and connecting an LLM with application functionality.

I also learned that building an AI application involves more than generating responses. Reliability, data correctness, input validation, and secure handling of information are equally important.

# AI Credit Card Advisor 💳

## Project Description
AI Credit Card Advisor is a Python-based application that helps users choose the best credit card based on their needs. It uses a CSV dataset containing credit card information and AI-powered search to recommend suitable cards.

## Features
- Read credit card details from CSV
- AI-based credit card recommendation
- Compare cashback, forex fee, annual fee, and lounge access
- Fast search using ChromaDB
- Natural language queries using Ollama

## Technologies Used
- Python
- Pandas
- Ollama
- ChromaDB
- Sentence Transformers

## Dataset
The dataset contains:
- Card Name
- Country
- Cashback
- Forex Fee
- Annual Fee
- Lounge Access
- Best For

## Installation

Install the required packages:

bash
pip install pandas chromadb sentence-transformers ollama


## Run the Project

bash
python credit_card_analyzer.py


## Example Questions

- Best credit card for travel?
- Which card has zero forex fee?
- Best cashback card in India?
- Which card provides lounge access?
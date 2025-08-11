import streamlit as st
import requests

# FastAPI backend URL
API_URL = "http://127.0.0.1:8000/query"  # Make sure your FastAPI server is running here

def query_backend(query: str):
    """Send query to FastAPI backend and retrieve response"""
    response = requests.post(API_URL, json={"query": query})
    if response.status_code == 200:
        return response.json()
    else:
        st.error(f"Error: {response.status_code} - {response.text}")
        return None

# Streamlit App UI
st.title("Hybrid RAG Query Interface")

# User input for the query
query = st.text_input("Enter your query:", "")

# When the user presses "Submit", send the query to the backend
if st.button("Submit"):
    if query.strip() != "":
        # Call the backend API
        result = query_backend(query)

        if result:
            # Display the results
            st.write(f"### Query: {query}")
            st.write("### Retrieved and Reranked Documents:")

            for i, doc in enumerate(result.get("retrieved_documents", [])):
                st.write(f"{i+1}. {doc}")

            st.success(f"Query processed successfully! Status: {result['status']}")
    else:
        st.warning("Please enter a query.")

from langchain.text_splitter import CharacterTextSplitter
from langchain.embeddings import HuggingFaceEmbeddings
from langchain import FAISS
from langchain.chains.question_answering import load_qa_chain
from langchain_groq import ChatGroq
from langchain.callbacks import get_openai_callback
from pypdf import PdfReader
import os

def process_text(text):
    text_splitter = CharacterTextSplitter(
        seperator="\n",
        chunk_size = 1000,
        chunk_overlap  = 200,
        length_function = len
    )
    chunks = text_splitter.split_text(text)

    embeddings = HuggingFaceEmbeddings(model_name = "sentence-transformers/all-MiniLM-L6-v2")

    knowledgeBase = FAISS.from_texts(chunks,embeddings)

    return knowledgeBase

def summarizer(pdf):
    if pdf is not None:
        pdf_reader = PdfReader(pdf)
        text = ""
        for page in pdf_reader.pages:
            text+=page.extract_text() or ""
        
        knowledgeBase = process_text(text)

        query = "Summarize the content of the uploaded pdf file in approximately 3-5 sentences."
        api = os.getenv("Groq_API")
        if query:
            docs = knowledgeBase.similarity_search(query)
            llm = ChatGroq(model="llama-3.1-8b-instant",temperature=0.1,groq_api_key = api)

            chain = load_qa_chain(llm,chain_type='stuff')

            with get_openai_callback() as cost:
                response = chain.run(input_documents=docs,questions=query)
                print(cost)
                return response
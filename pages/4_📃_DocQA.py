# import os to set API key
import os
from dotenv import load_dotenv
# import OpenAI as main LLM service
from langchain.llms import OpenAI
from langchain.embeddings import OpenAIEmbeddings
from langchain.callbacks import get_openai_callback
from langchain.chains.question_answering import load_qa_chain
# import langchain textsplitter
from langchain.text_splitter import RecursiveCharacterTextSplitter
# bring in streamlit for UI/app interface
import streamlit as st

# import pdf document loaders
from langchain.document_loaders import PyPDFLoader
from PyPDF2 import PdfReader

# import document handler
from langchain.docstore.document import Document
import pickle

# import chroma as the vector store
# from langchain.vectorstores import Chroma
from langchain.vectorstores import FAISS

# import vector store stuff
from langchain.agents.agent_toolkits import(
    create_vectorstore_agent,
    VectorStoreToolkit,
    VectorStoreInfo
)

# set API key for OpenAI service
# can sub this out for other LLM providers
# os.environ['OPENAI_API_KEY'] = st.secrets['OPENAI_API_KEY']
load_dotenv()

# create instance of OpenAI LLM and embedding model
llm = OpenAI(
    temperature = 0,
)
# embedding model
embeddings = OpenAIEmbeddings()


# create and load pdf loader
# loader = PyPDFLoader(r'C:\Users\Amirah\Python_Projects\LLM\investmentbanker\Guan Chong\Annual Report 2022-1.pdf')

# prompt templates

# aesthetics of the page
st.set_page_config(
    page_title='bentobytes DocQA',
    page_icon="🍱",
    layout="wide",
    initial_sidebar_state ='expanded'
    )
# st.image('https://media.licdn.com/dms/image/D560BAQHb0daDJSs2CQ/company-logo_100_100/0/1693288615562?e=1707350400&v=beta&t=EB5sSWREFJinLYZwu7izm-wBO8CwbGvvgJKgypkF8Y8', width=100)
st.title('🦜🔗 bentobytes DocQA')

# with st.sidebar:

# create a document uploader for the user
file_upload = st.file_uploader("Upload your file:")
# display file name
# st.write(file_upload.name)

# if a file is uploaded
if file_upload is not None:
    # swap out manual load with file upload
    loader = PdfReader(file_upload)
    # loader = PyPDFLoader(file_upload)

    text = ""
    for page in loader.pages:
        text += page.extract_text()

    # text splitter function 
    text_splitter = RecursiveCharacterTextSplitter(
        chunk_size = 500,
        chunk_overlap = 0,
        length_function = len
    )
    # split pages from pdf into chunks  
    document_chunks = text_splitter.split_text(text=text)
    # document_chunks = loader.load_and_split(textsplitter=text_splitter)

    #store pdf name
    store_name = file_upload.name[:-4]

    # check for existing file
    if os.path.exists(f"{store_name}.pkl"):
        with open(f"{store_name}.pkl", "rb") as f:
            vectorstore = pickle.load(f)
        # st.write('Embeddings loaded from local.')
    else:
        # if file doesnt exist, load documents into vector database
        vectorstore = FAISS.from_texts(document_chunks, embedding=embeddings)
        #Store the chunks in db (vector)
        with open(f"{store_name}.pkl", "wb") as f:
            pickle.dump(vectorstore, f)
        # st.write('Embedding completed.')

# create a text input box for the user
prompt = st.text_input('What would you like to know about in your document?')

# if the user hits enter
if prompt:
    # find relevant pages
    search = vectorstore.similarity_search(query=prompt, k=3)
    # then pass the prompt to the LLM
    # response = llm(prompt)
    # swap out raw llm for a chain
    chain = load_qa_chain(llm=llm, chain_type= "stuff")

    with get_openai_callback() as cb:
        response = chain.run(input_documents = search, question = prompt)
        print(cb)
    # and display to the UI
    st.write(response)

    # with a streamlit expander
    with st.expander('Document Similarity Search'):
        # write out the first
        st.write(search[0].page_content)
        st.write(search[1].page_content)
        st.write(search[2].page_content)
        
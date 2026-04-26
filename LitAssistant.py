#!/usr/bin/env python3.10

import json
import numpy as np
import ollama
import os


class LibraryAssistant:
	"""
		LibraryAssistant -
			requires python3.10 and the ollama library, and at least one model
		available_models - a list of available models. Make this a dict so that
			relevant info of each model is also stored e.g. parameter-size.
			We'll use simple models for simple tasks, complex models for complex tasks.
		tools - a list of tools that should be accessible to all LibAsst instances
	"""
	available_models = ['gemma3:1b'] # a list of available models.
									 # find a way to determine this more robustly
	tools = [] # a list of basic tools that every assistant should have
	
	def __init__(self):
		"""
			code_of_conduct - just the system message
			librarian_notes - a data structure that bundles the chunks of text
							  along with their embeddings.
							  We abstract this by pretending that the Librarian 
							  needs to take notes while reading abook.
		"""
		code_of_conduct = "You are a helpful library assistant"
		librarian_notes = None

	def read_notes(self, librarians_notebook):
		pass
	def write_notes(self, librarians_notebook, text):
		# embed the text and store the embedding into the notebook
		pass
	def highlight_notes(self, librarians_notebook, user_query, limit):
		"""returns a LibrarianNote object?
			takes a user query as input along with a positive int limit
			this abstracts the process of comparing the user_query with the embeddings,
			checking for similarity.
			Then we return a LibrarianNotebook object which has at most 'limit' many
			text chunks which are of highest similarity to the user query.
		"""
		'''
		def find_most_similar(needle, haystack):
    	"""
    	Compute cosine similarities between one vector (`needle`)
    	and a list of vectors (`haystack`), returning
    	a list of (similarity_score, index) pairs sorted descending.
    	"""
    	needle = np.array(needle, dtype=float)
    	needle_norm = np.linalg.norm(needle)
    	if needle_norm == 0:
    	    raise ValueError("Needle vector has zero norm.")
	
    	results = []
    	for i, item in enumerate(haystack):
    	    item = np.array(item, dtype=float)
    	    denom = needle_norm * np.linalg.norm(item)
    	    if denom == 0:
    	        sim = 0.0
    	    else:
    	        sim = np.dot(needle, item) / denom
    	    results.append((sim, i))
	
	    # Sort from most similar to least
    	results.sort(key=lambda x: x[0], reverse=True)
	    return results

		'''
		pass
	def respond_to_user(self, chat_context):
		''' generate a response. This locks the librarian into being a chatbot '''
	def lobotomize(self):
		''' please rename this to 'decimate'. it simplifies the reasoning of the
			assistant, in exchange for computation speed '''



class LibrarianNotebook:
	'''
	LibrarianNotebook - intended to abstract away the ugly details of RAG.
		it should NOT handle database management, but only act as an intermediary
		layer between the database of text and the LibraryAssistant.
		Think of it as notes that she (the assistant) scribbles while 'reading' a book.
		A LibrarianNotebook bundles chunks of text together with their embedding
		
		available_embed_models - a list of dicts of available models,
			storing the model name, parameter size and the dimension of the embedding.
	'''
	available_embed_models = None
	
	def __init__(self):
		notes = []

	def store_notes(self, filename, notes):
		''' serializes the embedding for efficiency '''
		if not os.path.exists(folder):
			os.makedirs(folder)
		with open(f'{folder}/{filename}-edb.json', 'w') as f:
			json.dump(notes, f)


	def retrieve_notes(self, filename):
		'''retrieves a stored embedding from disk'''
		jfname = f'{folder}/{filename}-edb.json'
		# check if file exists
		if not os.path.exists(jfname):
			return False
		with open(jfname, 'r') as f:
			return json.load(f)   

	def add_notes(self):
		pass
	def erase_notes(self):
		pass


'''
def main():
	"""
	collect filename as input
	have embeddings been serialized? If so, read from disk.
		if not, create and serialize.
	define system prompt, etc.
	collect user input in a loop
	use the RAG technique to generate a completion.
	"""
	filename = 'alice-ch1'
	folder = './' # current working directory
	# later we will create a tool for loading files on demand in the chat
	text_database = load_embeddings(folder, filename)
	embed_model = 'all-minilm:latest'
	if not text_database:
		# create the embeddings
		with open(f'{filename}.txt', encoding='utf-8-sig') as f:
			text_chunks = [
				{'id':i, 'text':chunk}
				for i, chunk in enumerate(f.readlines())
			]
		response = ollama.embed(
								model = embed_model,
								input = [tc['text'] for tc in text_chunks]
				   )
		for i, e in enumerate(response['embeddings']):
			# assuming i's same length as text_chunks and in order...
			# creates a new key called 'embedding'
			text_chunks[i]['embedding'] = e
		serialize_embeddings(folder, filename, text_chunks)
		text_database = text_chunks

	# text_database should be regular by now
	user_prompt = 'What is the title of the book uploaded and how many chapters are there?'
	user_prompt_response = ollama.embed(model=embed_model, input=user_prompt)
	user_prompt_embedding = user_prompt_response['embeddings'][0]
	text_embeddings = [td['embedding'] for td in text_database]

	similarity_scores = find_most_similar(
											user_prompt_embedding,
											text_embeddings
						                 )
	# i need a way to access all elements in db by id
	# pick the top 'limit' e.g. top '10'
	limit = 15
	best_results = ''
	for score in similarity_scores[0:limit-1]:
		#print(score, ':')
		index = score[1]
		#print('\t', text_database[index]['id'], text_database[index]['text'])
		#print('\t', text_database[index]['text'])
		best_results += text_database[index]['text'] + '\n'

	# now let the model answer the query
	system_prompt = """
		You are a studious library assistant who has been given text to analyze.
		You will answer queries about the text briefly and accurately.		
	"""
	model_name = 'gemma3:1b'
	history = [
		{'role': 'system', 'content': system_prompt},
		{'role': 'user', 'content': user_prompt+best_results}
	]
	response = ollama.chat(
							model = model_name,
							messages = history
				)
	print(response['message']['content'])
	
	
	-	Library_Assistant: the LLM-powered core of the application.
	The idea is that you interact with the library through her.
	For now, alls I care about implementing is the following functionality:
	-	book-fetch tool: ask her to fetch a book. She "checks" the library
		and if the book is available, she simply prints it out in full.
	-	Book queries: simply ask her to answer questions about the book in question.
	She can also summarize books, etc. I'll make the specification more rigorous later.
	Lib_Asst should herself have several sub-modules:
	-	LibAsst_BookReader: a roundabout way of saying "Embedding module"
		aka Librarian_Notes
	-	LibAsst_Toolkit: tools for the library assistant in particular


'''

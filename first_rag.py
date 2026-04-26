#!/usr/bin/env python3.10

"""JSON RAG
 RAG with Ollama, serialization with json (for efficiency)
 The text used is chapter 1 of Alice in Wonderland
 
 Better idea: Literature Teacher.
 Give her a tool - the power to read a text specified by name.
 Give her RAG capabilities - she can answer queries about the text
 Later make it object-oriented
 Then give it a GUI using tkinter, which I miss dearly
 Learn to serve LitTeacher across a network
 More tools - PDF_to_Text, Image_to_Text (OCR with Moondream), etc.
"""

import json
import numpy as np
import ollama
import os


# saves the embeddings to disk
def serialize_embeddings(folder, filename, embeddings):
	if not os.path.exists(folder):
		os.makedirs(folder)
	with open(f'{folder}/{filename}-edb.json', 'w') as f:
		json.dump(embeddings, f)


# give it the name of the file to be read, without the file extension
def load_embeddings(folder, filename):
	jfname = f'{folder}/{filename}-edb.json'
	# check if file exists
	if not os.path.exists(jfname):
		return False
	with open(jfname, 'r') as f:
		return json.load(f)   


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
	user_prompt = 'What is the title of the book uploaded and how many chapters are there? Who authored the book?'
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


if __name__ == '__main__':
	main()


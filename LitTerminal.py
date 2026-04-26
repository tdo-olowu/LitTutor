#!/usr/bin/env python3.10

import LitLibrary

speech_separator = '\n' + 20*'_' + '\n\n'
list_of_books = LitLibrary.write_down_books()
greeting = f'''
			Hello, welcome to the Amazing Library of Alexandria!
			My name is *insert_assistant_name* and I will be your guide.
			Request for any book you want and I will guide you through the book.
			Here are the available books:\n
			{list_of_books}
		   '''

def print_greeting():
	print(greeting)


def print_speech(speaker, text):
	''' prints the text elegantly '''
	print(speech_separator, end='')
	print(f'\t{speaker} > \n\t\t {text}', speech_separator)



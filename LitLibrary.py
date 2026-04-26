#!/usr/bin/env python3.10

"""

Library
This class is meant to abstract a collection of books.
I don't know what to do other hand just using a list of filenames.
Should I even bother with this? We'll see.
Maybe it could handle file conversions and all that crap.

Library: a database of all available books.
	By default, these will be text files saved on disk.
	For the prototype, it's just a list of file names

"""
available_books = ['alice-ch1.txt']

def write_down_books():
	books = ''
	for book in available_books:
		books += book + '\n'
	return books

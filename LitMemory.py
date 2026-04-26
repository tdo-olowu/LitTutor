#!/usr/bin/env python3.10

import ollama

class LitChatContext:
	''' abstracts away the chat context? '''
	def __init__(self, history):
		history = []
	
	def append_message(self, message_type, text_content, tool_call=False):
		'''
		message_types - 'system', 'user', 'assistant', 'tool'
		check against these types
		dealing with tools will be annoying, so create a special method for that
		'''
		message = {'role': message_type, 'content': text_content}
		self.history.append(message)
	
	def make_tool_call(self):
		'''
		use this whenever you want to call a tool?
		'''
		pass

	def resolve_tool_call(self):
		'''
		use this to handle a tool call.
		'''
		pass


'''
-	ChatContext: for managing long chats.
	We also need to be able to serialize chats if necessary.
'''

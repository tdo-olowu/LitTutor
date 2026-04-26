#!/usr/bin/env python3.10

import LitTerminal


if __name__ == "__main__":
	LitTerminal.print_greeting()
	LitTerminal.print_speech('Robert Frost', 'Some say the world will end in fire...')


"""
BARE-BONES PROGRAM FLOW (NO SERIALIZATION)
0. Start program. Program intro, LibAsst introduces herself (politely)
1. Ask LibAsst to suggest books for you.
   Alice in Wonderland is the default.
   I won't guard against nonsensical queries and assume that the user is smart and is
   acting in good faith.
2. You can start asking questions about the book.
   The system message is for only book-related stuff.
3. Quit if you want, or use the program for eternity.

"""


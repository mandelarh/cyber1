from lib2to3.pgen2.token import NUMBER

from sly import Lexer

class EmojiLexer(Lexer):
    tokens = {NAME, NUMBER, PLUS, TIMES, ASSIGN }
    ignore = ' \t'

    PLUS = r'\+'
    TIMES = r'\*'
    ASSIGN = r'='

    NAME = r'[😀😎🤖👻💀🦄🐍]'

    @_(r'\d+')
    def NUMBER(self, t):
        t.value = int(t.value)
        return t

    @_(r'\n+')
    def newline(self, t):
        self.lineno += len(t.value)


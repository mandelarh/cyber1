from sly import Parser
from emoji_lexer import EmojiLexer

class EmojiParser(Parser):
    tokens = EmojiLexer.tokens

    precedence = (('left', PLUS),('left', TIMES))

    def __init__(self):
        self.names = {}

    @_('NAME ASSIGN expr')
    def statement(self, p):
        self.names[p.NAME] = p.expr
        return (p.NAME, p.expr)

    @_('expr')
    def statement(self, p):
        return p.expr

    @_('expr PLUS expr')
    def expr(self, p):
        return p.expr0 + p.expr1

    @_('expr TIMES expr')
    def expr(self, p):
        return p.expr0 * p.expr1

    @_('NUMBER')
    def expr(self, p):
        return p.NUMBER

    @_('NAME')
    def expr(self, p):
        return self.names.get(p.NAME, 0)
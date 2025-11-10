from emoji_lexer import EmojiLexer
from empji_parser import EmojiParser

lexer = EmojiLexer()
parser = EmojiParser()

print("🎉 welcome to emojimatch! type expressions using emojis.")
print("Examples: 😀=5, 😎=3, 😀+😎*2\n")

while True:
    try:
        text = input("emojimath> ")
        if not text:
            continue
        result = parser.parse(lexer.tokenize(text))
        print("Result:", result)
    except EOFError:
        break
import emoji

def main():
    emo = input("Input: ")
    holder = emo
    emo = emoji.emojize(emo)
    if emo == holder:
        print(f"Output:", emoji.emojize(emo, language = "alias"))
    else:
        print(f"Output:", emo)
main()
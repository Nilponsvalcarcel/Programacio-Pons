secret = 7
intents = 0
intents_maxims = 4
encertat = False

while intents < intents_maxims:
    intent = int(input("Endevina el número (1-10): "))
    intents += 1

    if intent == secret:
        print("Enhorabona! L'has encertat!")
        encertat = True
        break
    elif intent < secret:
        print("És més gran!")
    else:
        print("És més petit!")

if not encertat:
    print(f"Has esgotat els intents. El número era el {secret}")

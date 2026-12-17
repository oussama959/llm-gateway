from llm import chat

context = ("RAG (Retrieval-Augmented Generation) is an AI technique: the system first "
           "searches a set of documents for relevant passages, then the language model "
           "uses those passages to write an accurate answer.")

system = ("Answer ONLY using the context below. If the answer is not in the context, "
          "reply exactly: I don't know.\n\nContext: " + context)

for question in ["What is RAG?", "What is the price of the premium plan?"]:
    answer, tokens = chat(question, system=system)
    print("Q:", question)
    print("R:", answer)
    print("Tokens :", tokens, "\n")
import nltk, nltk.data, sys

print("nltk version:", nltk.__version__)
print("\nNLTK data search paths:")
for p in nltk.data.path:
    print("  ", p)

print("\nChecking for averaged_perceptron_tagger...")
try:
    loc = nltk.data.find("taggers/averaged_perceptron_tagger")
    print("FOUND:", loc)
except Exception as e:
    print("FIND ERROR:", repr(e))

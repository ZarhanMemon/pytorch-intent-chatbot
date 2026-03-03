from nltk_utils import tokenize , stem , bag_of_words



sentence = "Hi hello , how are youing testing ?"

############################# Tokenizer

words = tokenize(sentence)

print(words)

############################## Stemmerize
easy_words = []

for w in words:
    easy_words.append( stem(w) )

print(easy_words)

############################## Bag of words

vocab = ["hello" , "hi" ,"bye" , "thanks" ]
sentences = [ "hello","hi" ,"thanks"]
 
bag = bag_of_words( sentences , vocab )

print( bag )
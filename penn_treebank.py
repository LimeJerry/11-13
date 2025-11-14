from nltk.tokenize import TreebankWordTokenizer
tokenizer = TreebankWordTokenizer()

# 표준 토큰화 예: Penn Treebank
text = "Starting a home-based restaurant may be an ideal. it doesn't have a food chain or restaurant of their own."
print('트리뱅크 워드토크나이저 :',tokenizer.tokenize(text))
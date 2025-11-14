# 어간 추출 알고리즘 : 포터 알고리즘(Porter Algorithm)
import nltk
nltk.download('punkt_tab')
from nltk.stem import PorterStemmer
from nltk.tokenize import word_tokenize

stemmer = PorterStemmer()
sentence = "This was not the map we found in Billy Bones's chest, but an accurate copy, complete in all things--names and heights and soundings--with the single exception of the red crosses and the written notes."
tokenized_sentence = word_tokenize(sentence)
print('어간 추출 전 :', tokenized_sentence)
print('어간 추출 후 :',[stemmer.stem(word) for word in tokenized_sentence])

# 어간 추출 속도는 표제어 추출보다 일반적으로 빠름
words = ['formalize', 'allowance', 'electricical']
print('어간 추출 전 :', words)
print('어간 추출 후 :', [stemmer.stem(word) for word in words])

# 포터 알고리즘 vs 랭커스터 스태머(Lancaster Stemmer)
from nltk.stem import LancasterStemmer

porter_stemmer = PorterStemmer()
lancaster_stemmer = LancasterStemmer()
words = ['policy', 'doing', 'organization', 'have', 'going', 'love', 'lives', 'fly', 'dies', 'watched', 'has', 'starting']
print('어간 추출 전 :', words)
print('포터 스테머의 어간 추출 후:',[porter_stemmer.stem(w) for w in words])
print('랭커스터 스테머의 어간 추출 후 :',[lancaster_stemmer.stem(w) for w in words])
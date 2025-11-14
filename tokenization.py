# 영어 코퍼스 토큰화 도구

# NLTK word_tokenize
from nltk.tokenize import word_tokenize
print('단어 토큰화1 :', word_tokenize("Don't be fooled by the dark sounding name, Mr. Jone's Orphanage is as cheery as cheery goes for a pastry shop."))

# NLTK WordPunctTokenizer
from nltk.tokenize import WordPunctTokenizer
print('단어 토큰화2 :', WordPunctTokenizer().tokenize("Don'tbe fooled by the dark sounding name, Mr. Jone's Orphanage isas cheery as cheery goes for a pastry shop."))

# Keras text_to_word_sequence
from tensorflow.keras.preprocessing.text import text_to_word_sequence
print('단어 토큰화3 :', text_to_word_sequence("Don't be fooled by the dark sounding name, Mr. Jone's Orphanage is as cheery as cheery goes for a pastry shop."))
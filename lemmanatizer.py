# WordNetLemmatizer
import nltk
from nltk.stem import WordNetLemmatizer

# 특징 : 단어 형태를 비교적 보존
# 주의 : 품사 정보 없이 수행 시 dy, ha처럼 부적절한 결과 가능
lemmatizer = WordNetLemmatizer()
words = ['policy', 'doing', 'organization', 'have', 'going', 'love', 'lives', 'fly', 'dies', 'watched', 'has', 'starting']
print('표제어 추출 전 :', words)
print('표제어 추출 후 :', [lemmatizer.lemmatize(word) for word in words])

# 품사 지정 시 정확한 lemma 반환
print(lemmatizer.lemmatize('dies', 'v'))
print(lemmatizer.lemmatize('watched', 'v'))
print(lemmatizer.lemmatize('has', 'v'))
### dictionary 자료형으로 정수 인코딩 ###
import nltk
from nltk.tokenize import sent_tokenize
from nltk.tokenize import word_tokenize
from nltk.corpus import stopwords

## 예제 텍스트 및 문장 토큰화
raw_text = "A barber is a person. a barber is good person. a barber is huge person. he Knew A Secret! The Secret He Kept is huge secret. Huge secret. His barber kept his word. a barber kept his word. His barber kept his secret. But keeping and keeping such a huge secret to himself was driving the barber crazy. the barber went up a huge mountain."
sentences = nltk.sent_tokenize(raw_text)

print(sentences)


### --------------------
print("\n--------------------\n")


## 단어 토큰화 + 전처리 과정
vocab = {}
preprocessed_sentences = []
stop_words = set(stopwords.words('english'))

for sentence in sentences:
    tokenized_sentence = word_tokenize(sentence)    # 단어 토큰화
    result = []
    for word in tokenized_sentence:
        word = word.lower()         # 1) 소문자화
        if word not in stop_words:  # 2) 불용어 제거
            if len(word) > 2:       # 3) 길이 2 이하 단어 제거
                result.append(word)
                if word not in vocab:
                    vocab[word] = 0
                vocab[word] += 1
    preprocessed_sentences.append(result)

print(preprocessed_sentences)


### --------------------
print("\n--------------------\n")


## 단어 사전(vocab) 생성 및 빈도수 계산
print('단어 집합 :',vocab)
print(vocab["barber"])          # 'barber'라는 단어의 빈도수 출력


### --------------------
print("\n--------------------\n")


## 빈도수 기준 정렬 → 정수 인덱스 부여
# vocab을 빈도수 기준으로 정렬
vocab_sorted = sorted(vocab.items(), key = lambda x:x[1], reverse = True)
print(vocab_sorted)


### --------------------
print("\n--------------------\n")


# 빈도수가 높은 단어부터 → 1, 2, 3, ... 순으로 정수 인덱스를 부여
word_to_index = {}
i = 0

for (word, frequency) in vocab_sorted :
    if frequency > 1 :      # 빈도수가 1보다 크지 않은 단어는 제외
        i = i + 1
        word_to_index[word] = i

print(word_to_index)


### --------------------
print("\n--------------------\n")


## 위 n개 단어만 사용
vocab_size = 5         # 상위 5개 단어만 사용
# 인덱스가 5 초과인 단어 제거
words_frequency = [word for word, 
                   index in word_to_index.items() if index >= vocab_size + 1]

# 해당 단어에 대한 인덱스 정보를 삭제
for w in words_frequency:
    del word_to_index[w]

print(word_to_index)


### --------------------
print("\n--------------------\n")


## OOV 토큰 추가하기
word_to_index['OOV'] = len(word_to_index) + 1
print(word_to_index)


### --------------------
print("\n--------------------\n")


## 문장을 정수 시퀀스로 인코딩
encoded_sentences = []
for sentence in preprocessed_sentences:
    encoded_sentence = []
    for word in sentence:
        try:
            # 단어 집합에 있는 단어라면 해당 단어의 정수를 리턴.
            encoded_sentence.append(word_to_index[word])
        except KeyError:
            # 만약 단어 집합에 없는 단어라면 'OOV'의 정수를 리턴.
            encoded_sentence.append(word_to_index['OOV'])
    encoded_sentences.append(encoded_sentence)
    
print(encoded_sentences)


### --------------------
print("\n--------------------\n")


### Counter를 이용한 정수 인코딩 ###

## Counter를 이용한 단어 빈도수 계산
print(preprocessed_sentences)


### --------------------
print("\n--------------------\n")


## 모든 단어를 하나의 리스트로 만들기

# words = np.hstack(preprocessed_sentences)으로도 수행 가능.
all_words_list = sum(preprocessed_sentences, [])
print(all_words_list)


### --------------------
print("\n--------------------\n")


## sum(preprocessed_sentences, [])

all_words_list = [word for sentence in preprocessed_sentences for word in sentence]


### --------------------
print("\n--------------------\n")


## Counter로 단어 빈도수 계산

from collections import Counter
vocab = Counter(all_words_list)
print(vocab)

# 'barber'라는 단어의 빈도수 출력
print(vocab["barber"])


### --------------------
print("\n--------------------\n")


## 상위 n개 단어만 선택하기 (most_common)

vocab_size = 5
vocab = vocab.most_common(vocab_size)       # 등장 빈도수가 높은 상위 5개의 단어만 저장
vocab

## 높은 빈도 단어에 낮은 인덱스 부여

word_to_index = {}
i = 0
for (word, frequency) in vocab :
    i = i + 1
    word_to_index[word] = i
print(word_to_index)

## 한국어에서 불용어 제거하기
from konlpy.tag import Okt

okt = Okt()
example = "고기를 아무렇게나 구우려고 하면 안 돼. 고기라고 다 같은 게 아니거든. 예컨대 삼겹살을 구울 때는 중요한 게 있지."
stop_words = "를 아무렇게나 구 우려 고 안 돼 같은 게 구울 때"

stop_words = set(stop_words.split(' '))     # 불용어 문자열을 공백 기준으로 나눈 후 집합으로 변환
word_tokens = okt.morphs(example)           # 형태소 분석을 통한 토큰화
result = [word for word in word_tokens if not word in stop_words]       # 불용어가 아닌 단어만 남기기

print('불용어 제거 전 :', word_tokens)
print('불용어 제거 후 :', result)
from gtts import gTTS
from pydub import AudioSegment

# Văn bản tiếng Nhật
text = "おはようございます。応援していただきありがとうございます。"

# Tạo file mp3 bằng gTTS
tts = gTTS(text=text, lang="ja")
tts.save("output.mp3")

# Chuyển mp3 sang wav
sound = AudioSegment.from_mp3("output.mp3")
sound.export("output.wav", format="wav")

print("✅ Created output.wav successfully!")

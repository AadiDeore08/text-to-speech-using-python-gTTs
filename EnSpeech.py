from gtts import gTTS

text = "Hello, welcome to the world of text-to-speech conversion using gTTS." \
"My name is Ella, and I am here to assist you with your text-to-english-speech needs."\
"Hope you find this tool useful and enjoy the experience of converting text to speech!"\
"How can I assist you further today?"

tts = gTTS(text=text, lang='en')
tts.save("English.mp3")

print("Audio file 'English.mp3' has been created successfully.")
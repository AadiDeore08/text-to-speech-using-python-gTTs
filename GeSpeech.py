from gtts import gTTS

text = (
    "Hallo und willkommen in der Welt der Text-zu-Sprache-Umwandlung mit gTTS. "\
    "Ich heiße Ella und bin hier, um Sie bei der Umwandlung von Text in englische Sprache zu unterstützen. "\
    "Ich hoffe, dieses Tool ist hilfreich für Sie und Sie haben Freude daran, Text in Sprache umzuwandeln! "\
    "Wie kann ich Ihnen heute sonst noch behilflich sein?"
)

tts = gTTS(text=text, lang='de')
tts.save("German.mp3")

print("Audio file 'German.mp3' has been created successfully.")
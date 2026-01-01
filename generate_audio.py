from gtts import gTTS

text = (
    "Data Structures and Algorithms, or D S A, form the foundation of efficient programming. "
    "Data structures organize information, while algorithms define the steps to solve a problem. "
    "Together, they help developers write faster and more optimized code."
)

# Generate audio
tts = gTTS(text=text, lang='en', slow=False)
tts.save("dsa.mp3")

print("✅ Audio file 'dsa.mp3' created successfully!")

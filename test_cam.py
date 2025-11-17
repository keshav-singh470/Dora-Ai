def transcribe_with_groq(audio_filepath):
    client = Groq(api_key="Ysk_qE32YPec9RO15p5ytgKLWGdyb3FYVxCmH8ggtti5ola5f4kzpg9E")
    stt_model = "whisper-large-v3"
    with open(audio_filepath, "rb") as audio_file:
        transcription = client.audio.transcriptions.create(
            model=stt_model,
            file=audio_file,
            language="en"
        )

    # Debug print
    print("🔍 Full API Response:", transcription)
    print("🗣️ Extracted Text:", transcription.text)
    
    return transcription.text

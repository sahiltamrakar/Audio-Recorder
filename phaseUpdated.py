import speech_recognition as sr
import os

class Recorder:

    def __init__(self):
        self.r = sr.Recognizer()
        self.recording = False

    # Helper function: next number file
    def get_next_number(self, folder):
        files = os.listdir(folder)
        return len(files) + 1

    def recordFunc(self):
        askUserToRecord = input("Would you like to record (yes/no): ").lower()

        if askUserToRecord != "yes":
            print("Exiting...")
            return

        print("Assistant Started.... Say 'start recording' to begin.")

        while True:
            with sr.Microphone() as source:
                print("Listening....")
                audio = self.r.listen(source)

            try:
                text = self.r.recognize_google(audio, language="en-IN").lower()
                print("You said:", text)

                # Start recording
                if "start recording" in text:
                    self.recording = True
                    print("Recording mode ON")
                    continue

                # Stop recording
                if "stop recording" in text:
                    self.recording = False
                    print("Recording stopped")
                    break

                # Save text and audio if recording is ON
                if self.recording:
                    # TEXT
                    text_num = self.get_next_number("TextRecordings")
                    text_path = f"TextRecordings/{text_num}.txt"
                    with open(text_path, 'w', encoding='utf-8') as f:
                        f.write(text)
                    print(f"Text saved: {text_path}")

                    # AUDIO
                    audio_num = self.get_next_number("AudioRecordings")
                    audio_path = f"AudioRecordings/{audio_num}.wav"
                    with open(audio_path, 'wb') as f:
                        f.write(audio.get_wav_data())
                    print(f"Audio saved: {audio_path}")

            except sr.UnknownValueError:
                print("Could not understand audio")
            except sr.RequestError:
                print("Network error")

# 🔥 Run
obj = Recorder()
obj.recordFunc()

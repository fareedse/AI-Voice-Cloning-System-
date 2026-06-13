from langdetect import detect

class LanguageDetector:

    def detect_language(self, text):

        return detect(text)
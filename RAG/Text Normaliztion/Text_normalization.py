import re

class TextNormalization:
    def __init__(self, data):
        if type(data) == str:
            
            self.data = data
        else:
            print("Invalid data type")


    def remove_html_tags(self,data:str) -> str:
        self.data = re.sub(r'</?[a-zA-Z0-9]+>', '', self.data)
    def remove_urls(self) :
        self.data = re.sub(r'http\S+|www\S+|https\S+', '', self.data)
    def 

        # # Convert to lowercase
        # normalized_text = self.text.lower()
        # # Remove punctuation
        # normalized_text = re.sub(r'[^\w\s]', '', normalized_text)
        # # Remove extra whitespace
        # normalized_text = re.sub(r'\s+', ' ', normalized_text).strip()
    def handling_emoji(self)-> str:  
        option = input(
            '''Select option
            replace emoji - option 1
            Text emoji: option 2'''
        )
        if option == 1:
            self.data = emoji.replace_emoji(self.data, '')
        elif option == 2:
            self.data = emoji.demojize(self.data)
        else:
            raise ValueError("Invalid option")
        except Exception as e:
            print(f"Error: {e}")
    def correct_spelling(self) -> str:
        from textblob import TextBlob
        self.data = str(TextBlob(self.data).correct())
    def remove_duplicate_content(self) -> str:
        data = []
        for sentence in self.data.split('\n\n'):
            if sentence not in data:
                data.append(sentence)
        self.data = " ".join(data)
    
    def remove_punctuation(self) -> str:
        import string
        punc = string.punctuation
        self.data = re.sub(f"[{punc}]", "", self.data)
        # return normalized_text

    def remove_extra_whitespace(self) -> str:
        self.data = re.sub(r'\s+', ' ', self.data).strip()  
    def tokenize(self) -> str:
        pass
    def stem_text(self, text):
        from nltk.stem import PorterStemmer
        self.stemmer = PorterStemmer()
        return [self.stemmer.stem(word) for word in text.lower().split()]

    def lemmatize_text(self, text, pos="v"):
        from nltk.stem import WordNetLemmatizer
        self.lemmatizer = WordNetLemmatizer()
        return [self.lemmatizer.lemmatize(word, pos=pos) for word in text.lower().split()]



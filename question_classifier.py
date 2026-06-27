import re


class QuestionClassifier:

    def __init__(self):
        self.categories = {
		"reading comprehension":[
			"impression",
			"according to the text",
			"the text mainly discusses",
			"best title",
			"mainly discussses",
			"what is the text about",
			"the purpose of the text",
			"the text tells us"
		],
           	 "main idea": [
                	"main idea",
               		"main purpose",
		        "main points",
               	        "mainly talks about"
		],

            "detail information": [
                "why",
                "what did",
                "when",
                "where",
                "who"
            ],

            "vocabulary": [
                "phrase",
                "mean",
                "meaning",
                "word"
            ],

            "moral value": [
                "lesson",
                "moral"
            ],

            "character traits": [
                "personality",
                "traits",
                "character"
            ],

            "prediction": [
                "most likely",
                "will happen"
            ],

            "supporting details": [
                "support",
                "evidence"
            ],

            "cause and effect": [
                "because",
                "effect",
                "cause"
            ]
        }

    def classify(self, question_text):

        text = question_text.lower()

        for category, keywords in self.categories.items():

            for keyword in keywords:

                if keyword in text:
                    return category

        return "reading comprehension"

    def analyze_questions(self, full_text):

        questions = re.findall(
            r'(\d+\..*?)(?=\n\d+\.|\Z)',
            full_text,
            re.S
        )

        result = []

        for q in questions:
            question_line = q.split("\n")[0]
            category = self.classify(question_line)

            result.append(
                {
                    "question": q[:150],
                    "category": category
                }
            )

        return result

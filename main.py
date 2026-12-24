import json
import os

from kivy.app import App
from kivy.metrics import dp
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.scrollview import ScrollView
from kivy.uix.button import Button

from parser import DocumentParser
from question_classifier import QuestionClassifier


REFERENCE_FILE = "data/teks_referensi.docx"
QUESTION_FILE = "data/soal.docx"


def resolve_asset(relative_path):
    if os.path.exists(relative_path):
        return os.path.abspath(relative_path)
    return os.path.abspath(relative_path)


def create_report():
    parser = DocumentParser()
    reference_text = parser.read_docx(resolve_asset(REFERENCE_FILE))
    question_text = parser.read_docx(resolve_asset(QUESTION_FILE))
    analysis = QuestionClassifier().analyze_questions(question_text)

    summary = {}
    for item in analysis:
        category = item["category"]
        summary[category] = summary.get(category, 0) + 1

    return {
        "reference_length": len(reference_text),
        "question_count": len(analysis),
        "category_summary": summary,
        "questions": analysis,
    }


class TesKemampuanBahasaInggrisApp(App):
    title = "Tes Kemampuan Bahasa Inggris"

    def build(self):
        root = BoxLayout(
            orientation="vertical",
            padding=dp(12),
            spacing=dp(10),
        )

        header = Label(
            text="[b]Tes Kemampuan Bahasa Inggris[/b]",
            markup=True,
            size_hint_y=None,
            height=dp(48),
            color=(1, 1, 1, 1),
        )
        root.add_widget(header)

        reload_button = Button(
            text="Analisis Soal",
            size_hint_y=None,
            height=dp(44),
            background_color=(0.18, 0.55, 0.76, 1),
        )
        reload_button.bind(on_release=self.reload_report)
        root.add_widget(reload_button)

        self.content = ScrollView(
            size_hint=(1, 1),
            do_scroll_x=False,
        )
        self.results = BoxLayout(
            orientation="vertical",
            padding=dp(4),
            spacing=dp(8),
            size_hint_y=None,
        )
        self.results.bind(
            minimum_height=self.results.setter("height")
        )
        self.content.add_widget(self.results)
        root.add_widget(self.content)

        self.reload_report()
        return root

    def reload_report(self, *args):
        self.results.clear_widgets()
        try:
            report = create_report()
            with open(
                resolve_asset("sample_output.json"),
                "w",
                encoding="utf-8",
            ) as output:
                json.dump(report, output, ensure_ascii=False, indent=4)

            summary_text = "\n".join(
                "{}: {}".format(category.title(), count)
                for category, count in report["category_summary"].items()
            )
            self.results.add_widget(
                self.make_card(
                    "[b]Ringkasan[/b]\n"
                    "Jumlah soal: {}\n"
                    "Panjang teks referensi: {} karakter\n\n{}".format(
                        report["question_count"],
                        report["reference_length"],
                        summary_text,
                    )
                )
            )

            for item in report["questions"]:
                text = "[b]Kategori: {}[/b]\n\n{}".format(
                    item["category"].title(),
                    item["question"],
                )
                self.results.add_widget(self.make_card(text))
        except Exception as error:
            self.results.add_widget(
                self.make_card(
                    "[b]Gagal memuat aplikasi[/b]\n\n{}".format(error)
                )
            )

    def make_card(self, text):
        label = Label(
            text=text,
            markup=True,
            size_hint_y=None,
            text_size=(None, None),
            halign="left",
            valign="top",
            color=(0.12, 0.12, 0.12, 1),
        )
        label.bind(
            width=lambda instance, value: setattr(
                instance, "text_size", (value - dp(24), None)
            )
        )
        label.bind(
            texture_size=lambda instance, value: setattr(
                instance, "height", max(dp(68), value[1] + dp(24))
            )
        )
        card = BoxLayout(
            orientation="vertical",
            size_hint_y=None,
            padding=dp(12),
        )
        card.bind(minimum_height=card.setter("height"))
        card.add_widget(label)
        card.height = label.height + dp(24)
        return card


if __name__ == "__main__":
    TesKemampuanBahasaInggrisApp().run()

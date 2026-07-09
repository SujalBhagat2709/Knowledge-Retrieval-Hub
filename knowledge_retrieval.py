import json
import os
import re
from collections import defaultdict


class KnowledgeRetrieval:

    def __init__(self):

        self.database_file = "knowledge_base.json"

        self.documents = []

        self.inverted_index = defaultdict(set)

        self.load_documents()

        self.build_index()

    def load_documents(self):

        if os.path.exists(self.database_file):

            try:

                with open(

                    self.database_file,

                    "r",

                    encoding="utf-8"

                ) as file:

                    self.documents = json.load(file)

            except:

                self.documents = []

    def save_documents(self):

        with open(

            self.database_file,

            "w",

            encoding="utf-8"

        ) as file:

            json.dump(

                self.documents,

                file,

                indent=4

            )

    def tokenize(self, text):

        words = re.findall(

            r"[a-zA-Z0-9]+",

            text.lower()

        )

        return words

    def build_index(self):

        self.inverted_index = defaultdict(set)

        for document in self.documents:

            words = self.tokenize(

                document["content"]

            )

            for word in words:

                self.inverted_index[word].add(

                    document["id"]

                )

    def add_document(self):

        print("\n========== ADD DOCUMENT ==========\n")

        title = input(

            "Document Title: "

        ).strip()

        if title == "":

            print("\nInvalid Title.")

            return

        print("\nEnter Document Content")

        print("Press ENTER twice to finish.\n")

        lines = []

        while True:

            line = input()

            if line == "":

                break

            lines.append(line)

        content = "\n".join(lines)

        if content == "":

            print("\nDocument cannot be empty.")

            return

        document = {

            "id": len(self.documents) + 1,

            "title": title,

            "content": content

        }

        self.documents.append(

            document

        )

        self.save_documents()

        self.build_index()

        print("\nDocument Indexed Successfully.")

    def view_documents(self):

        if not self.documents:

            print("\nNo Documents Available.")

            return

        print("\n========== DOCUMENT LIBRARY ==========\n")

        for document in self.documents:

            print(

                "ID :", document["id"]

            )

            print(

                "Title :", document["title"]

            )

            preview = document["content"]

            if len(preview) > 100:

                preview = preview[:100] + "..."

            print(

                "Preview :"

            )

            print(preview)

            print("-" * 60)

    def view_document(self):

        if not self.documents:

            print("\nNo Documents Available.")

            return

        document_id = int(

            input(

                "\nDocument ID: "

            )

        )

        for document in self.documents:

            if document["id"] == document_id:

                print(

                    "\n========== DOCUMENT ==========\n"

                )

                print(

                    "Title :",

                    document["title"]

                )

                print()

                print(

                    document["content"]

                )

                return

        print("\nDocument Not Found.")

    def search_documents(self):

        if not self.documents:

            print("\nNo Documents Available.")

            return

        query = input(

            "\nSearch Query: "

        ).strip().lower()

        if query == "":

            print("\nInvalid Query.")

            return

        keywords = self.tokenize(

            query

        )

        scores = defaultdict(int)

        for keyword in keywords:

            if keyword in self.inverted_index:

                for document_id in self.inverted_index[keyword]:

                    scores[document_id] += 1

        if not scores:

            print("\nNo Matching Documents Found.")

            return

        ranking = sorted(

            scores.items(),

            key=lambda item: item[1],

            reverse=True

        )

        print("\n========== SEARCH RESULTS ==========\n")

        for document_id, score in ranking:

            document = next(

                doc

                for doc in self.documents

                if doc["id"] == document_id

            )

            print(

                "Title :",

                document["title"]

            )

            print(

                "Relevance Score :",

                score

            )

            preview = document["content"]

            if len(preview) > 120:

                preview = preview[:120] + "..."

            print(

                "Preview :"

            )

            print(preview)

            print("-" * 60)

    def update_document(self):

        if not self.documents:

            print("\nNo Documents Available.")

            return

        document_id = int(

            input(

                "\nDocument ID: "

            )

        )

        for document in self.documents:

            if document["id"] == document_id:

                print(

                    "\nCurrent Title :",

                    document["title"]

                )

                title = input(

                    "New Title: "

                ).strip()

                print(

                    "\nEnter New Content"

                )

                print(

                    "Press ENTER twice to finish.\n"

                )

                lines = []

                while True:

                    line = input()

                    if line == "":

                        break

                    lines.append(line)

                content = "\n".join(lines)

                if title != "":

                    document["title"] = title

                if content != "":

                    document["content"] = content

                self.save_documents()

                self.build_index()

                print("\nDocument Updated.")

                return

        print("\nDocument Not Found.")

    def delete_document(self):

        if not self.documents:

            print("\nNo Documents Available.")

            return

        document_id = int(

            input(

                "\nDocument ID: "

            )

        )

        for document in self.documents:

            if document["id"] == document_id:

                self.documents.remove(

                    document

                )

                self.save_documents()

                self.build_index()

                print(

                    "\nDocument Deleted."

                )

                return

        print("\nDocument Not Found.")

    def statistics(self):

        total_documents = len(

            self.documents

        )

        total_words = 0

        unique_words = len(

            self.inverted_index

        )

        for document in self.documents:

            total_words += len(

                self.tokenize(

                    document["content"]

                )

            )

        print(

            "\n========== KNOWLEDGE STATISTICS ==========\n"

        )

        print(

            "Documents      :",

            total_documents

        )

        print(

            "Indexed Words  :",

            unique_words

        )

        print(

            "Total Words    :",

            total_words

        )

        if total_documents > 0:

            print(

                "Average Words  :",

                round(

                    total_words /

                    total_documents,

                    2

                )

            )
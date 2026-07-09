from knowledge_retrieval import KnowledgeRetrieval


class RetrievalHub:

    def __init__(self):

        self.retrieval = KnowledgeRetrieval()

    def display_menu(self):

        while True:

            print("\n")

            print("=" * 60)

            print("            KNOWLEDGE RETRIEVAL HUB")

            print("=" * 60)

            print("1. Add Document")

            print("2. View All Documents")

            print("3. View Document")

            print("4. Search Documents")

            print("5. Update Document")

            print("6. Delete Document")

            print("7. Statistics")

            print("8. Exit")

            choice = input("\nEnter Choice: ").strip()

            if choice == "1":

                self.retrieval.add_document()

            elif choice == "2":

                self.retrieval.view_documents()

            elif choice == "3":

                try:

                    self.retrieval.view_document()

                except ValueError:

                    print("\nInvalid Document ID.")

            elif choice == "4":

                self.retrieval.search_documents()

            elif choice == "5":

                try:

                    self.retrieval.update_document()

                except ValueError:

                    print("\nInvalid Document ID.")

            elif choice == "6":

                try:

                    self.retrieval.delete_document()

                except ValueError:

                    print("\nInvalid Document ID.")

            elif choice == "7":

                self.retrieval.statistics()

            elif choice == "8":

                print("\nThank You For Using Knowledge Retrieval Hub!")

                break

            else:

                print("\nInvalid Choice.")


if __name__ == "__main__":

    hub = RetrievalHub()

    hub.display_menu()
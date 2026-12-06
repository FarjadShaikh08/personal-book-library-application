import tkinter as tk
from tkinter import messagebox, ttk
from table_helper import make_table
from open_library import SearchError
from bookSearch import search_function, filtering_Status_funciton, filtering_rating_function, sorting

# The reading-status values for use in multiple widgets.
READING_STATUSES = ("Want to read", "Reading", "Finished")
# The personal-rating values, including the unrated option.
PERSONAL_RATINGS = ("Unrated", "1", "2", "3", "4", "5")

class BookWindow(tk.Toplevel):
    """Add a catalog result or edit a saved book's personal details."""

    def __init__(self, app, book=None):
        # Attach this dialog to the main-library window and keep app context.
        super().__init__(app.root)
        self.app = app
        # Store an existing book for edit mode or None for add mode.
        self.book = book

        # Choose the title and make the dialog modal until it is closed.
        self.title("Edit Book" if book else "Add Book")
        # Match the dialog's native surface to the cream ttk theme.
        self.configure(background="#F7F4EC")
        self.grab_set()
        # Allow Escape to close the dialog consistently.
        self.bind("<Escape>", lambda event: self.destroy())

        # Create a padded body container for all dialog controls.
        body = ttk.Frame(self, padding=15)
        body.pack(fill="both", expand=True)

        # Add mode starts with catalog search; edit mode starts with book details.
        if book is None:
            self.build_catalog_search(body)
        else:
            # The saved catalog data provides the title and author.
            # Use Georgia for the dialog's prominent book title.
            ttk.Label(
                body, text=book["title"], font=("Georgia", 13, "bold"),
                wraplength=400,
            ).pack(anchor="w")
            # Display the author's name below the title.
            ttk.Label(body, text=book["author"], wraplength=400).pack(anchor="w")

        # Keep the reading-status selector in both dialog modes.
        ttk.Label(body, text="Reading status").pack(anchor="w", pady=(12, 2))
        self.status_box = ttk.Combobox(body, values=READING_STATUSES, state="readonly")
        # Edit mode uses the saved status; add mode starts with the first status.
        self.status_box.set(book["status"] if book else READING_STATUSES[0])
        self.status_box.pack(fill="x")

        # Keep the personal-rating selector in both dialog modes.
        ttk.Label(body, text="My rating").pack(anchor="w", pady=(8, 2))
        self.rating_box = ttk.Combobox(body, values=PERSONAL_RATINGS, state="readonly")
        # Translate a database null rating to the visible "Unrated" option.
        self.rating_box.set(
            str(book["rating"]) if book and book["rating"] is not None else "Unrated"
        )
        self.rating_box.pack(fill="x")

        # Create Cancel and Save at the lower right of the dialog.
        actions = ttk.Frame(body)
        actions.pack(anchor="e", pady=(14, 0))

        # Cancel closes this dialog without saving changes.
        ttk.Button(actions, text="Cancel", command=self.destroy).pack(
            side="left", padx=(0, 6)
        )
        # Use the shared green primary style for saving in either mode.
        self.save_button = ttk.Button(
            actions,
            text="Save changes" if book else "Add to collection",
            command=self.save,
            style="Primary.TButton",
        )
        self.save_button.pack(side="left")

        # Add mode waits for a catalog selection before saving is allowed.
        if book is None:
            self.save_button.configure(state="disabled")
            # Save only after the catalog table reports a selection.
            self.results.bind("<<TreeviewSelect>>", self.result_selected)
            # Start add mode with keyboard in the catalog search field.
            self.catalog_entry.focus_set()

    def build_catalog_search(self, parent):
        """Build the catalog-search controls and result table for add mode."""
        # Explain the the text input on the search row.
        ttk.Label(parent, text="Search the catalog by title or author").pack(anchor="w")

        # Keep the entry and search button together in one horizontal row.
        search_row = ttk.Frame(parent)
        search_row.pack(fill="x", pady=6)

        # Use title or author text entered by the user.
        self.catalog_entry = ttk.Entry(search_row)
        self.catalog_entry.pack(side="left", fill="x", expand=True, padx=(0, 6))
        # Allow Enter to run the catalog search.
        self.catalog_entry.bind("<Return>", self.search_catalog)

        # Run catalog search with a forest-green primary action button.
        ttk.Button(
            search_row,
            text="Search",
            command=self.search_catalog,
            style="Primary.TButton",
        ).pack(side="right")

        # Limit catalog results to the fields for selection.
        columns = (("title", "Title", 240), ("author", "Author", 180))
        table_frame, self.results = make_table(parent, columns, height=6)
        table_frame.pack(fill="both", expand=True)
        # Keep the full catalog records so the selected row keeps its ID.
        self.catalog_books = {}
        self.catalog_results = []
        # Start catalog results in title order, matching the main collection table.
        self.sort_field = "title"
        self.sort_descending = False
        # Make the title and author headings sort the catalog results.
        for field, heading, width in columns:
            self.results.heading(
                field,
                command=lambda selected_field=field: self.sort_by(selected_field),
            )

        # Tell the user next steps after catalog results appear.
        self.search_message = ttk.Label(parent, text="Select a result to add it.")
        self.search_message.pack(anchor="w", pady=(4, 0))

    def search_catalog(self, event=None):
        """Search the catalog and refresh the selectable result table."""
        # Clear old result rows before starting a new catalog search.
        self.results.delete(*self.results.get_children())
        self.catalog_books.clear()
        self.catalog_results = []
        # Require a new selection before the save action can run.
        self.save_button.configure(state="disabled")

        query = self.catalog_entry.get().strip()
        if not query:
            self.search_message.configure(text="Enter a title or author to search.")
            return

        # Ask the library service for catalog records and display their titles/authors.
        try:
            books = self.app.library.search_catalog(query)
        except SearchError as error:
            # Tell the user why nothing showed up (e.g. the search was too broad).
            self.search_message.configure(text=str(error))
            return
        self.catalog_results = books
        self.display_catalog_results()

        count = len(books)
        self.search_message.configure(
            text="No matching books found."
            if count == 0
            else f"{count} result{'s' if count != 1 else ''}. Select one to add it."
        )

    def display_catalog_results(self):
        """Display catalog results in the current title or author sort order."""
        # Preserve the selected catalog record while rebuilding the sorted rows.
        selection = self.results.selection()
        selected_book = self.catalog_books.get(selection[0]) if selection else None
        books = sorting(self.catalog_results, self.sort_field, self.sort_descending)

        self.results.delete(*self.results.get_children())
        self.catalog_books.clear()
        for index, book in enumerate(books):
            row_id = str(index)
            self.catalog_books[row_id] = book
            self.results.insert(
                "", "end", iid=row_id, values=(book["title"], book["author"])
            )

            # Keep the selected book selected even though sorting changes row IDs.
            if book is selected_book:
                self.results.selection_set(row_id)
                self.results.focus(row_id)

        self.result_selected()

    def sort_by(self, field):
        """Toggle the sort direction for the active title or author column."""
        # Match the collection table: new columns start ascending, repeat clicks reverse.
        if field == self.sort_field:
            self.sort_descending = not self.sort_descending
        else:
            self.sort_field = field
            self.sort_descending = False
        self.display_catalog_results()

    def result_selected(self, event=None):
        """Enable saving when the catalog table contains a selected row."""
        # Convert  any catalog result selected into button state.
        state = "normal" if self.results.selection() else "disabled"
        self.save_button.configure(state=state)

    def save(self):
        """Save the add or edit operation."""
        status = self.status_box.get()
        if status not in READING_STATUSES:
            messagebox.showerror("Invalid status", "Choose a reading status.")
            return

        # Store an unrated book as None and ratings as integers.
        rating_text = self.rating_box.get()
        if rating_text not in PERSONAL_RATINGS:
            messagebox.showerror("Invalid rating", "Choose a rating from the list.")
            return
        rating = None if rating_text == "Unrated" else int(rating_text)

        # library service methods; this GUI passes the selected book details.
        if self.book is None:
            selection = self.results.selection()
            if not selection:
                messagebox.showerror("No book selected", "Select a catalog result first.")
                return

            catalog_book = self.catalog_books[selection[0]]
            if not catalog_book.get("id"):
                messagebox.showerror(
                    "Missing book ID", "This catalog result cannot be added."
                )
                return

            # Add the selected catalog record with the user's personal details.
            self.app.library.add_book(catalog_book, status, rating)
        else:
            # Update only the selected book's personal details.
            self.app.library.update_book(self.book["id"], status, rating)

        # Refresh the collection after a successful save, then close the dialog.
        self.app.refresh()
        self.destroy()

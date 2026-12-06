import tkinter as tk
from tkinter import messagebox, ttk
from table_helper import make_table
from book_gui import BookWindow
from bookSearch import search_function, filtering_Status_funciton, filtering_rating_function, sorting

# The allowed reading-status values once for use in multiple widgets.
READING_STATUSES = ("Want to read", "Reading", "Finished")
# The allowed personal-rating values, including the unrated option.
PERSONAL_RATINGS = ("Unrated", "1", "2", "3", "4", "5")
# Shared palette values keep every window aligned with the requested theme.
BACKGROUND = "#F7F4EC"
PRIMARY = "#245443"
TEXT = "#252A27"


def configure_theme(root):
    """Apply the universal Cream Background, Green Buttons, and Georgia text theme."""
    style = ttk.Style(root)
    # Use a theme whose element colors can be customized.
    style.theme_use("clam")
    # Set Georgia and the base palette for widgets without a specialized style.
    style.configure(".", background=BACKGROUND, foreground=TEXT, font=("Georgia", 10))
    # Keep container surfaces and labels on the cream background.
    style.configure("TFrame", background=BACKGROUND)
    style.configure("TLabel", background=BACKGROUND, foreground=TEXT)
    # Give every button the forest-green background and light text.
    style.configure(
        "TButton",
        background=PRIMARY,
        foreground=BACKGROUND,
        padding=(10, 5),
        borderwidth=0,
    )
    # Keep the same green background during hover and while a button is disabled.
    style.map(
        "TButton",
        background=[("active", PRIMARY), ("disabled", PRIMARY)],
        foreground=[("disabled", BACKGROUND)],
    )
    # Use white input fields while keeping charcoal text.
    style.configure(
        "TEntry",
        fieldbackground="#FFFFFF",
        foreground=TEXT,
        insertcolor=TEXT,
        padding=5,
    )
    # keep white field color for read-only dropdowns as well.
    style.configure(
        "TCombobox",
        fieldbackground="#FFFFFF",
        background=BACKGROUND,
        foreground=TEXT,
        arrowcolor=PRIMARY,
        padding=4,
    )
    style.map(
        "TCombobox",
        fieldbackground=[("readonly", "#FFFFFF")],
        foreground=[("readonly", TEXT)],
    )
    # Make table rows readable and show selection using the primary color.
    style.configure(
        "Treeview",
        background="#FFFFFF",
        fieldbackground="#FFFFFF",
        foreground=TEXT,
        rowheight=27,
        font=("Georgia", 10),
    )
    style.map(
        "Treeview",
        background=[("selected", PRIMARY)],
        foreground=[("selected", BACKGROUND)],
    )
    # Match table headings to the cream surface and bold their labels.
    style.configure(
        "Treeview.Heading",
        background=BACKGROUND,
        foreground=TEXT,
        font=("Georgia", 10, "bold"),
        padding=6,
    )
    # Lighten the heading background when the pointer hovers over it.
    style.map("Treeview.Heading", background=[("active", "#E9E4D8")])


class LibraryWindow:
    """Main window for viewing and managing the personal collection."""

    # Describe all collection columns in the order they appear in the table.
    COLUMNS = (
        ("title", "Title", 225),
        ("author", "Author", 180),
        ("status", "Reading status", 125),
        ("online_rating", "Online rating", 100),
        ("rating", "My rating", 85),
    )

    def __init__(self, root, library):
        # Keep references to the top-level window and collection service.
        self.root = root
        self.library = library
        # Map book IDs to visible book records for later reference.
        self.visible_books = {}
        # Start the table in title order, with ascended sorting.
        self.sort_field = "title"
        self.sort_descending = False

        # Configure the main window title and size constraints.
        root.title("Personal Book Library")
        # Set the shared widget styles before constructing themed controls.
        configure_theme(root)
        # Match the native window surface to the themed ttk containers.
        root.configure(background=BACKGROUND)
        root.geometry("860x500")
        root.minsize(640, 350)

        # Create the padded main layout and make the table area expandable.
        body = ttk.Frame(root, padding=15)
        body.pack(fill="both", expand=True)
        body.columnconfigure(0, weight=1)
        body.rowconfigure(2, weight=1)

        # Display the collection heading in a larger Georgia font.
        ttk.Label(
            body,
            text="Personal Book Library",
            font=("Georgia", 18, "bold"),
        ).grid(row=0, column=0, sticky="w", pady=(0, 12))

        # Create the search and filter controls in a dedicated row.
        filters = ttk.Frame(body)
        filters.grid(row=1, column=0, sticky="ew", pady=(0, 12))
        filters.columnconfigure(0, weight=1)

        # Add a text search field for title and author.
        ttk.Label(filters, text="Title or author").grid(
            row=0, column=0, sticky="w"
        )
        self.search_entry = ttk.Entry(filters)
        # Expand the search box across the remaining width of its column.
        self.search_entry.grid(row=1, column=0, padx=(0, 8), sticky="ew")
        # Search when the user presses Enter in the search.
        self.search_entry.bind("<Return>", self.refresh)

        # Add a read-only dropdown to filter by reading status.
        ttk.Label(filters, text="Reading status").grid(
            row=0, column=1, sticky="w"
        )
        self.status_filter = ttk.Combobox(
            filters,
            values=("All statuses",) + READING_STATUSES,
            state="readonly",
            width=14,
        )
        # Select the option that does not restrict reading status as default.
        self.status_filter.current(0)
        self.status_filter.grid(row=1, column=1, padx=(0, 8))
        # Refresh automatically after a status selection changes.
        self.status_filter.bind("<<ComboboxSelected>>", self.refresh)
        # Add a read-only dropdown to filter by personal rating.
        ttk.Label(filters, text="My rating").grid(
            row=0, column=2, sticky="w"
        )
        self.rating_filter = ttk.Combobox(
            filters,
            values=("All ratings",) + PERSONAL_RATINGS,
            state="readonly",
            width=11,
        )
        # Select the option that does not restrict personal rating as default.
        self.rating_filter.current(0)
        self.rating_filter.grid(row=1, column=2, padx=(0, 8))
        # Refresh automatically after a selection changes.
        self.rating_filter.bind("<<ComboboxSelected>>", self.refresh)

        # Provide a forest-green search action alongside Enter-key search.
        ttk.Button(
            filters, text="Search", command=self.refresh, style="Primary.TButton"
        ).grid(
            row=1, column=3
        )

        # Each row uses the book's ID, even after sorting or filtering.
        table_frame, self.tree = make_table(body, self.COLUMNS, height=12)
        table_frame.grid(row=2, column=0, sticky="nsew")

        # Turn each heading into a button that changes the sort field.
        for field, heading, width in self.COLUMNS:
            self.tree.heading(
                field,
                command=lambda selected_field=field: self.sort_by(selected_field),
            )

        # Keep edit and delete functionality synchronized with row selection.
        self.tree.bind("<<TreeviewSelect>>", self.update_buttons)

        # Create the action row below the table.
        actions = ttk.Frame(body)
        actions.grid(row=3, column=0, sticky="ew", pady=(12, 6))

        # Use the forest-green primary style for the main add action.
        ttk.Button(
            actions,
            text="Add",
            command=self.open_add_window,
            style="Primary.TButton",
        ).pack(side="left")

        # Edit should require one selected row.
        self.edit_button = ttk.Button(
            actions, text="Edit", command=self.open_edit_window, state="disabled"
        )
        self.edit_button.pack(side="left", padx=6)

        # Delete should require one selected row.
        self.delete_button = ttk.Button(
            actions, text="Delete", command=self.delete_book, state="disabled"
        )
        self.delete_button.pack(side="left")

        # Place refresh on the right as a convenience.
        ttk.Button(actions, text="Refresh", command=self.refresh).pack(
            side="right"
        )

        # Reserve a label for showing the number of matching visible books.
        self.count_label = ttk.Label(body)
        self.count_label.grid(row=4, column=0, sticky="w")

        # add the initial table with the collection data.
        self.refresh()

    def refresh(self, event=None):
        """Display books matching the active search, filters, and sort."""
        # Give books with no rating the same filter value as unrated books without mutating library data.
        books = [
            dict(book, rating="Unrated")
            if book.get("rating") is None
            else book
            for book in self.library.list_books()
        ]
        # Apply the active view controls before rebuilding the table.
        books = search_function(books, self.search_entry.get().strip())
        books = filtering_Status_funciton(books, self.status_filter.get())
        books = filtering_rating_function(books, self.rating_filter.get())
        books = sorting(books, self.sort_field, self.sort_descending)

        for row_id in self.tree.get_children():
            self.tree.delete(row_id)

        self.visible_books.clear()

        for book in books:
            row_id = str(book["id"])
            self.visible_books[row_id] = book

            self.tree.insert(
                "",
                "end",
                iid=row_id,
                values=(
                    book["title"],
                    book["author"],
                    book["status"],
                    book["online_rating"],
                    book["rating"],
                ),
            )

        count = len(books)
        self.count_label.configure(text=f"{count} book" if count == 1 else f"{count} books")
        self.update_buttons()

    def sort_by(self, field):
        """Toggle the sort direction for the active field or start sorting another field."""
        # A selected column starts as ascending; clicking it again reverses direction.
        if field == self.sort_field:
            self.sort_descending = not self.sort_descending
        else:
            self.sort_field = field
            self.sort_descending = False
        self.refresh()

    def update_buttons(self, event=None):
        """Enable row-dependent actions only while a table row is selected."""
        # Selection is converted into an enabled or disabled widget state.
        state = "normal" if self.tree.selection() else "disabled"
        # Keep edit and delete in sync with the current selection.
        self.edit_button.configure(state=state)
        self.delete_button.configure(state=state)

    def open_add_window(self):
        """Open the dialog for adding a catalog result to the collection."""
        BookWindow(self)

    def open_edit_window(self):
        """Open the dialog for editing the currently selected collection row."""
        selection = self.tree.selection()
        # Guard against stale or programmatic calls with no selection.
        if selection:
            BookWindow(self, self.visible_books[selection[0]])

    def delete_book(self):
        """Delete the selected book through the collection service."""
        selection = self.tree.selection()
        # Return safely if this action is triggered without a selection.
        if not selection:
            return
        # Reserved for the delete operation that will remove the selected book.
        book = self.visible_books[selection[0]]
        self.library.delete_book(book["id"])
        self.refresh()



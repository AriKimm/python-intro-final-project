# Book Search

Book Search is a command-line program where users can find books using the Open Library API. Users can search by author or title, view book information, navigate through search results, and filter books by decade.

## API

This project uses the [Open Library Search API](https://openlibrary.org/dev/docs/api/search)

## Installation

1. Clone this repository:
```bash
git clone https://github.com/AriKimm/python-intro-   final-project.git  
cd python-intro-final-project
```
2. Create and activate a virtual environment:   
```bash
python -m venv .venv   
```
   For Git Bash on Windows:      
```bash
source .venv/Scripts/activate 
```   
   For macOS/Linux   
```bash
source .venv/bin/activate
```
3. Install dependencies:
```bash
pip install -r requirements.txt
```
## Usage
```bash
python main.py
```
When the program starts, users are welcomed to Book Search and can choose to search for books or exit.

After selecting the search option, users can choose to search by author or title and enter their search term. The program then displays matching books along with the current page, total matching records, and number of books displayed.

## CLI Interactions

The program includes the following options:

• Search for books – Choose to search by author or title and enter a search term.

• Next page (A) – Move forward through the search results.

• Previous page (B) – Return to the previous page of results.

• Filter by decade (C) – Filter books based on their publication decade.

• Export current page to CSV (D) - Clean and export books from current page into a CSV file.

• Main Menu (E) – Return to the main menu to start another search or exit the program.

• Exit (Main Menu) – Choose the exit option to close the program.

## Extention Track

Option B - Data Cleaning

This extention adds data cleaning and CSV export to the Book Search CLI. Users can export book info from their current search page to a CSV file.

## Data Cleaning Decisions

The CSV includes the title, author, publication year, subjects, and page count. Records without titles are skipped. Missing authors and subjects are shown as "Unknown", while years and page counts will be left blank. They will also be converted to integers, subjects will be combined in a single text field. 

## Video Demo 

[Book Search CLI](https://www.loom.com/share/2a0f4d8c5e5c45d3a3fa507fc501611f)
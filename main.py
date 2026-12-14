import requests
import csv
import os

API_URL = 'https://openlibrary.org/search.json'

def fetch_data(search_type, query, limit=20, offset=0):
    '''Fetch book data from Open Library.'''

    params = {
        search_type: query,
        'limit': limit,
        'offset': offset,
        'fields': 'title,author_name,first_publish_year,subject,number_of_pages_median'
    }

    try:
        response = requests.get(API_URL, params=params, timeout=10)
        response.raise_for_status()
        return response.json()
    except requests.exceptions.RequestException as e:
        print(f"Error: could not fetch data. {e}")
        return None


def process_data(data):
    '''Extract book info into a list of dictionaries.'''

    books = []

    for book in data.get('docs', []):
        parsed_book = {
            'title': book.get('title'),
            'author': book.get('author_name') or ['Unknown'],
            'year': book.get('first_publish_year'),
            'subjects': book.get('subject') or [],
            'pages': book.get('number_of_pages_median')
        }
        books.append(parsed_book)
    return books

def clean_data(records):
    '''Cleans book records before exporting to CSV.
    Skips records without title and deals with missing values.'''

    cleaned = []

    for record in records:
        title = record.get('title')

        if not title or not title.strip():
            continue

        author = ', '.join(record.get('author') or ['Unknown'])

        year_value = record.get('year')

        try:
            year = int(year_value)
        except (ValueError, TypeError):
            year = ''

        #Convert subject list to one CSV string.
        subjects_value = record.get('subjects')

        if subjects_value:
            subjects = '; '.join(subjects_value)
        else:
            subjects = 'Unknown'

        pages_value = record.get('pages')

        try:
            pages = int(pages_value)
        except (ValueError, TypeError):
            pages = ''

        cleaned.append({
            'title': title.strip(),
            'author': author,
            'year': year,
            'subjects': subjects,
            'pages': pages
        })
    return cleaned

def display_results(results):
    '''Print results to the terminal in a readable format.'''

    if not results:
        print('No books found.')
        return

    for index, book in enumerate(results, start=1):
        authors = ', '.join(book['author'])
        subjects = ', '.join(book['subjects'][:3])

        print(f"\n{index}. {book['title']}")
        print(f"   Author: {authors}")
        print(f"   Year published: {book['year'] or 'Unknown'}")
        print(f"   Page count: {book['pages'] or 'Unknown'}")
        print(f"   Subject: {subjects or 'Unknown'}")

    print(f'\nTotal books displayed: {len(results)}')


def filter_by_decade(books):
    decade_input = input(
        'Enter decade (ex: 1990): '
    ).strip()

    if not decade_input.isdigit():
        print('Please enter valid decade.')
        return

    decade = int(decade_input)

    if decade %10 != 0:
        print('Enter a decade starting year, such as 1930.')
        return

    filtered_books = []

    for book in books:
        year = book['year']

        if year is not None and decade <= year < decade + 10:
            filtered_books.append(book)

    display_results(filtered_books)


def search_books():
    '''Search books and browse paginated results.'''

    print('\nSearch by: ')
    print('1. Author')
    print('2. Title')

    choice = input('Choose an option: ').strip()

    if choice == '1':
        search_type = 'author'
    elif choice == '2':
        search_type = 'title'
    else:
        print('Wrong selection.')
        return

    query = input('Enter your search: ').strip()
    if not query:
        print('Search must be filled.')
        return

    limit = 20
    offset = 0

    while True:
        data = fetch_data(search_type, query, limit, offset)

        if data is None:
            return

        books = process_data(data)
        total_results = data.get('numFound', 0)

        if not books:
            print('No books found.')
            return

        current_page = (offset // limit) +1
        total_pages = (total_results + limit -1) // limit

        print(f'\nPage {current_page} of {total_pages}')
        print(f'Total matching records: {total_results}')

        display_results(books)

        print('\nOptions:')
        print('A. Next page')
        print('B. Previous page')
        print('C. Filter by decade')
        print('D. Export current page to CSV')
        print('E. Main Menu')

        action = input('Choose an option: ').strip().upper()

        if action == 'A':
            if offset + limit < total_results:
                offset += limit
            else:
                print('Currently on the last page.')

        elif action == 'B':
            if offset >= limit:
                offset -= limit
            else:
                print('On the first page.')

        elif action == 'C':
            filter_by_decade(books)

        elif action == 'D':
            cleaned_books = clean_data(books)
            export_to_csv(cleaned_books)

        elif action == 'E':
            return

        else:
            print('Invalid option.')


def main():
    print('Welcome to Book Search!')

    while True:
        print('\nMain Menu')
        print('1. Search for books')
        print('2. Exit')

        choice = input('Choose an option: ').strip()

        if choice == '1':
            search_books()
        elif choice == '2':
            print('Thanks for using Book Search!')
            break
        else:
            print('Invalid option. Please choose 1 or 2.')

def export_to_csv(records):
    '''Export cleaned book records to a CSV file.'''

    if not records:
        print('Not able to export.')
        return

    filename = os.path.join(
        os.getcwd(),
        'book_search.csv'
    )

    fieldnames = ['title', 'author', 'year', 'subjects', 'pages']

    try:
        with open(filename, 'w', newline='', encoding='utf-8') as file:
            writer = csv.DictWriter(file, fieldnames=fieldnames)
            writer.writeheader()
            writer.writerows(records)

        print(f'Successfully exported {len(records)} books!')
        print(f'File saved as: {filename}')

    except OSError as error:
        print(f'Unable to save CSV file: {error}')

if __name__ == '__main__':
    main()

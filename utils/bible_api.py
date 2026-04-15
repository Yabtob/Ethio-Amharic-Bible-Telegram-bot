import json
import os

def get_chapter(book, chapter):
    # Load the bible data
    bible_path = os.path.join(os.path.dirname(__file__), '..', 'amharic-bible-json', 'amharic_bible.json')
    with open(bible_path, 'r', encoding='utf-8') as f:
        bible = json.load(f)["books"]
    
    # Find the book
    for b in bible:
        if b['title'] == book:
            # Find the chapter
            for ch in b['chapters']:
                if ch['chapter'] == str(chapter):
                    verses = ch['verses']
                    text = ""
                    for i, v in enumerate(verses[:5], 1):  # limit to first 5 verses
                        text += f"{i}. {v}\n\n"
                    return text
    return "Book or chapter not found"
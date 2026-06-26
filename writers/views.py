from django.shortcuts import render, redirect

WRITERS_DATA = {
    "Hemingway": {
        "name": "Эрнест Хемингуэй",
        "bio": "Американский писатель и журналист, лауреат Нобелевской премии по литературе (1954).",
        "books": [
            {"slug": "The_Old_Man_and_the_Sea", "title": "«Старик и море»", "desc": "Повесть о старом рыбаке.", "year": 1952},
            {"slug": "The_Sun_Also_Rises", "title": "«И восходит солнце»", "desc": "Роман о потерянном поколении.", "year": 1926},
            {"slug": "For_Whom_the_Bell_Tolls", "title": "«По ком звонит колокол»", "desc": "Роман о гражданской войне в Испании.", "year": 1940},
        ]
    },
    "Shakespeare": {
        "name": "Уильям Шекспир",
        "bio": "Английский поэт и драматург.",
        "books": [
            {"slug": "Hamlet", "title": "«Гамлет»", "desc": "Трагедия о принце датском.", "year": 1603},
            {"slug": "Romeo_and_Juliet", "title": "«Ромео и Джульетта»", "desc": "История трагической любви.", "year": 1597},
        ]
    }
}

BOOKS_TOP = [
    {"title": "Война и мир", "author": "Л. Н. Толстой", "year": 1869, "desc": "Эпический роман."},
    {"title": "Преступление и наказание", "author": "Ф. М. Достоевский", "year": 1866, "desc": "Психологический роман."},
    {"title": "Мастер и Маргарита", "author": "М. А. Булгаков", "year": 1967, "desc": "Мистический роман."},
    {"title": "Анна Каренина", "author": "Л. Н. Толстой", "year": 1877, "desc": "Трагическая история любви."},
    {"title": "Евгений Онегин", "author": "А. С. Пушкин", "year": 1833, "desc": "Роман в стихах."},
]

def home(request):
    return render(request, "writers/home.html", {"title": "Главная"})

def writers_list(request):
    writer_name = request.GET.get('writers')
    year_str = request.GET.get('year')

    if writer_name:
        if writer_name not in WRITERS_DATA:
            return redirect('writers')

        writer = WRITERS_DATA[writer_name]

   
        if year_str is not None:
            try:
                year = int(year_str)
            except ValueError:
                return redirect('writer_detail', name=writer_name)

            filtered_books = [b for b in writer["books"] if b["year"] == year]
            if not filtered_books:
               
                return redirect('writer_detail', name=writer_name)

          
            return render(request, "writers/writers_filtered.html", {
                "title": f"Книги {writer['name']} ({year})",
                "writer": writer,
                "year": year,
                "books": filtered_books,
                "name": writer_name,
            })

       
        return redirect('writer_detail', name=writer_name)


    writer_list = [(key, data["name"]) for key, data in WRITERS_DATA.items()]
    return render(request, "writers/writers.html", {
        "title": "Писатели",
        "writers": writer_list,
    })

def books_top(request):
    return render(request, "writers/books.html", {
        "title": "Топ лучших книг",
        "books": BOOKS_TOP,
    })

def writer_detail(request, name):
    if name not in WRITERS_DATA:
        return redirect('writers')
    data = WRITERS_DATA[name]
    return render(request, "writers/writer_detail.html", {
        "title": data["name"],
        "writer": data,
        "name": name, 
    })

def book_detail(request, position):
    try:
        pos = int(position)
    except ValueError:
        return redirect('books')
    index = pos - 1
    if index < 0 or index >= len(BOOKS_TOP):
        return redirect('books')
    book = BOOKS_TOP[index]
    return render(request, "writers/book_detail.html", {
        "title": f"{pos}. {book['title']}",
        "book": book,
        "position": pos,
    })

def writer_book_detail(request, writer_name, book_slug):
    if writer_name not in WRITERS_DATA:
        return redirect('writers')
    writer = WRITERS_DATA[writer_name]

    book = None
    for b in writer["books"]:
        if b["slug"] == book_slug:
            book = b
            break

    if not book:
        return redirect('writer_detail', name=writer_name)

    return render(request, "writers/writer_book_detail.html", {
        "title": book["title"],
        "writer": writer,
        "book": book,
        "writer_name": writer_name,
    })

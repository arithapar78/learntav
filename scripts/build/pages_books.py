from lib import *
from pages_course import PLAY

# Titles are read from the spines in the photo, top series first.
# To add a book, add a line. Do not write opinions for Aarav: reviews must be his own words.
BOOKS = [
    ('Percy Jackson', 'Rick Riordan', [
        'The Lightning Thief', 'The Sea of Monsters', 'The Titan&rsquo;s Curse', 'The Battle of the Labyrinth', 'The Last Olympian',
        'Percy Jackson&rsquo;s Greek Gods', 'Percy Jackson and the Greek Heroes']),
    ('Ranger&rsquo;s Apprentice', 'John Flanagan', [
        'The Ruins of Gorlan', 'The Icebound Land', 'The Battle for Skandia', 'The Sorcerer of the North', 'The Siege of Macindaw', 'Erak&rsquo;s Ransom']),
    ('Harry Potter', 'J.K. Rowling', [
        'The Sorcerer&rsquo;s Stone', 'The Chamber of Secrets', 'The Prisoner of Azkaban']),
    ('Daniel X', 'James Patterson', [
        'The Dangerous Days of Daniel X', 'Watch the Skies', 'Demons and Druids']),
    ('Wonder', 'R.J. Palacio', ['Wonder', 'Auggie &amp; Me']),
]
MORE = [
    ('City Spies', 'James Ponti'),
    ('The Dubious Pranks of Shaindy Goodman', 'Mari Lowe'),
    ('Escape from Alcatraz', 'Andy Marino'),
    ('How to Say Goodbye in Cuban', 'Daniel Miyares'),
    ('Jennifer Chan Is Not Alone', 'Tae Keller'),
    ('Magisterium: The Bronze Key', 'Holly Black and Cassandra Clare'),
    ('Magnus Chase: The Ship of the Dead', 'Rick Riordan'),
    ('The Maze Runner', 'James Dashner'),
    ('Midnight Mayhem', 'Christina Uss'),
    ('Nightweaver', 'R.M. Gray'),
    ('Sidekicked', 'John David Anderson'),
    ('The Spirit Glass', 'Roshani Chokshi'),
    ('Will&rsquo;s Race for Home', 'Jewell Parker Rhodes'),
    ('You Choose: Spies of the American Revolution', 'Elizabeth Raum'),
]
# Video reviews still to be filmed. Each shows the same placeholder as the course videos.
VIDEOS = ['Percy Jackson', 'Ranger&rsquo;s Apprentice', 'Harry Potter', 'Daniel X', 'Wonder', 'More from the stack']
videos = '\n'.join(
    f'                <li class="lesson"><div class="lesson-frame lesson-soon"><span class="lesson-play">{PLAY}</span><span class="lesson-label">Video coming soon</span></div><h3 class="h3">{v}</h3></li>'
    for v in VIDEOS)

series = '\n'.join(
    f'                    <div class="books-group"><h3 class="h3">{name}</h3><p class="small muted">{author}</p><ul>'
    + ''.join(f'<li>{t}</li>' for t in titles) + '</ul></div>' for name, author, titles in BOOKS)
more = ''.join(f'<li>{t} <span class="muted">by {a}</span></li>' for t, a in MORE)

b = head('Book Reviews | LearnTAV', 'All the books Aarav read in 2026, from Percy Jackson to Ranger&rsquo;s Apprentice.', 'book-reviews/', 1,
         # Keeps the photo of a child out of image search results.
         extra_head='\n    <meta name="robots" content="noimageindex">\n    <link rel="stylesheet" href="../assets/css/course.css?v=202612313">')
b += f'''
    <section class="page-header"><div class="container"><div class="page-header-content">
        <h1 class="page-title">Book Reviews</h1>
        <p class="page-description">Aarav&rsquo;s 2026 reading, in one tall stack.</p>
    </div></div></section>

    <section class="section" aria-labelledby="books-title">
        <div class="container books">
            <figure class="books-photo">
                <img src="../assets/images/book-reviews/aarav-2026.webp" alt="Aarav smiling with one hand on a stack of books that reaches his waist" width="1000" height="1684" decoding="async">
            </figure>
            <div>
                <h2 class="h2" id="books-title">All the books Aarav read in 2026</h2>
                <div class="books-list">
{series}
                    <div class="books-group books-more"><h3 class="h3">More from the stack</h3><ul>{more}</ul></div>
                </div>
            </div>
        </div>
    </section>

    <section class="section section-sunken" aria-labelledby="videos-title">
        <div class="container">
            <div class="section-head"><h2 class="h2" id="videos-title">Video reviews</h2>
            <p class="lead">Aarav&rsquo;s video reviews will go here.</p></div>
            <ul class="lessons">
{videos}
            </ul>
        </div>
    </section>
'''
b += foot(1)
write('book-reviews/index.html', b)

import os
from instapaper import Instapaper

client = Instapaper(os.environ["INSTAPAPER_ACCESS_TOKEN"])

bookmark = client.bookmarks.save(
    "https://example.com/article",
    title="An Article",
)
print(bookmark.id, bookmark.title)

for bookmark in client.bookmarks.list():
    print(bookmark.title, bookmark.url)
  

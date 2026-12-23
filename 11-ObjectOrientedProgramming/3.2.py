# class definition
class Song:
    def __init__(self,wykonawca,tytuł_utworu,album,rok):
        self.wykonawca = wykonawca
        self.tytuł_utworu = tytuł_utworu
        self.album = album
        self.rok = rok

    def __str__(self):
        return f'Performer: {self.wykonawca}\nTitle: {self.tytuł_utworu}\nAlbum: {self.album}\nYear: {self.rok}'

# object creation
song1 = Song("Ed Sheeran","Hearts Don't Break Around Here","Divide","2017")
song2 = Song("Queen","Bohemian Rhapsody","A Night at the Opera","1975")

## object usage
print(song1)
print()
print(song2)
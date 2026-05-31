from django.db import models

class Reader(models.Model):
    first_name = models.CharField(max_length=100, verbose_name="Ім'я")
    last_name = models.CharField(max_length=100, verbose_name="Прізвище")
    phone = models.CharField(max_length=20, verbose_name="Контактний телефон")
    email = models.EmailField(verbose_name="Email")
    date_joined = models.DateField(verbose_name="Дата запису")

    def __str__(self):
        return f"{self.first_name} {self.last_name}"


class Book(models.Model):
    title = models.CharField(max_length=200, verbose_name="Назва книги")
    author = models.CharField(max_length=100, verbose_name="Автор")
    year = models.IntegerField(verbose_name="Рік видання")
    genre = models.CharField(max_length=100, verbose_name="Стиль/Жанр")
    publisher = models.CharField(max_length=100, verbose_name="Видавництво")
    
    # Зв'язок: якщо reader=Null, книга в бібліотеці. Якщо вказано читача — вона у нього.
    reader = models.ForeignKey(
        Reader, 
        on_delete=models.SET_NULL, 
        null=True, 
        blank=True, 
        related_name='books',
        verbose_name="У кого на руках"
    )

    def __str__(self):
        return self.title
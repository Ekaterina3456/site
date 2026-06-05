from django.db import models


class HomePage(models.Model):
    """все данные о постах"""
    title = models.CharField("Заголовок", max_length=100)
    description = models.TextField('Текст')
    date = models.DateField('Дата')
    img = models.ImageField("Изображения", upload_to='image/%Y')
    # boolean_ = models.NullBooleanField(title, date)

    def __str__(self):
        return f'{self.title}'

    class Meta:
        """Класс, который позволяет делать более удобочитаемый вывод"""
        verbose_name = 'Запись на главной странице'
        verbose_name_plural = 'Записи на главной странице'

class PostFederation(models.Model):
    """все данные о постах"""
    title = models.CharField("Заголовок", max_length=100)
    description = models.TextField('Текст')
    date = models.DateField('Дата')
    img = models.ImageField("Изображения", upload_to='image/%Y')
    # boolean_ = models.NullBooleanField(title, date)

    def __str__(self):
        return f'{self.title}'

    class Meta:
        """Класс, который позволяет делать более удобочитаемый вывод"""
        verbose_name = 'Запись на странице Федерации'
        verbose_name_plural = 'Записи на странице Федерации'

class Calendar(models.Model):
    """все данные о постах"""
    title = models.CharField("Заголовок", max_length=100)
    date = models.DateField('Дата публикации')
    date2 = models.DateField('Дата предстоящего события')
    town = models.CharField('Город', max_length=100)
    img = models.ImageField("Изображения", upload_to='image/%Y')
    status = models.BooleanField('Завершено')
    # boolean_ = models.NullBooleanField(title, date)

    def __str__(self):
        return f'{self.title}'

    class Meta:
        """Класс, который позволяет делать более удобочитаемый вывод"""
        verbose_name = 'Календарь событий'
        verbose_name_plural = 'Календарь событий'

class School(models.Model):
    """все данные о постах"""
    title = models.CharField("Заголовок", max_length=100)
    description = models.TextField('Текст')
    date = models.DateField('Дата')
    # img = models.ImageField("Изображения", upload_to='image/%Y')
    # boolean_ = models.NullBooleanField(title, date)

    def __str__(self):
        return f'{self.title}'

    class Meta:
        """Класс, который позволяет делать более удобочитаемый вывод"""
        verbose_name = 'Школа Нард'
        verbose_name_plural = 'Школа Нард'

class MediaFiles(models.Model):
    """все данные о постах"""
    title = models.CharField("Заголовок", max_length=100)
    description = models.TextField('Текст', max_length=150)
    date = models.DateField('Дата')
    img = models.ImageField("Изображения", upload_to='image/%Y')
    # boolean_ = models.NullBooleanField(title, date)

    def __str__(self):
        return f'{self.title}'

    class Meta:
        """Класс, который позволяет делать более удобочитаемый вывод"""
        verbose_name = 'Фотографии'
        verbose_name_plural = "Фотографии"

# class Menu(models.Model):
#
#     name = models.CharField('Пункт меню', max_length=100)
#     link_to_site = models.CharField('Ссылка', max_length=300)
#
#     def __str__(self):
#         return f'{self.name}'
#
#     class Meta:
#         verbose_name = 'Пункт меню'
#         verbose_name_plural = 'Пункты меню'
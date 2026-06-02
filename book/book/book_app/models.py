from django.db import models

# Create your models here.
class BookModel(models.Model):
    book_id=models.AutoField(primary_key=True)
    book_title=models.CharField(max_length=200)
    book_des=models.CharField(max_length=200)
    book_type=models.CharField(max_length=200)
    book_author=models.CharField(max_length=200)
    book_price=models.DecimalField(max_digits=10,decimal_places=2)
    book_quantity=models.IntegerField()
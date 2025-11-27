from django.db import models

# Create your models here.

class UserDetail(models.Model):
    FullName = models.CharField(max_length=100)
    Email = models.EmailField(unique=True)
    Password = models.CharField(max_length=50)
    RegDate = models.DateTimeField(auto_now_add=True)
    


class ExpenseDetail(models.Model):
    User = models.ForeignKey(UserDetail, on_delete=models.CASCADE) # Foreign key to link expense to a user and (on_delete=models.CASCADE) if user is deleted, all their expenses are also deleted
    ExpenseCost = models.FloatField()
    ExpenseItem = models.CharField(max_length=200, null=True, blank=True)
    ExpenseDate = models.DateField(null=True, blank=True)
    NoteDate = models.DateTimeField(auto_now_add=True)
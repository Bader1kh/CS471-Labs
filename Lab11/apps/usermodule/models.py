from django.db import models


class Address(models.Model):
    city = models.CharField(max_length=100)

    def __str__(self):
        return self.city


class Student(models.Model):
    name = models.CharField(max_length=100)
    age = models.IntegerField()
    address = models.ForeignKey(Address, on_delete=models.CASCADE)

    def __str__(self):
        return self.name

class Student2(models.Model):
    name = models.CharField(max_length=100)
    age = models.IntegerField()
    addresses = models.ManyToManyField(Address)

    def __str__(self):
        return self.name


class StudentPhoto(models.Model):
    name = models.CharField(max_length=100)
    image = models.ImageField(upload_to='student_photos/')

    def __str__(self):
        return self.name
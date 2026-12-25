from django.contrib.auth.models import AbstractUser
from django.core.validators import MaxValueValidator, MinValueValidator
from django.db import models
from phonenumber_field.modelfields import PhoneNumberField

class Country(models.Model):
    country_name = models.CharField(max_length=50,unique=True)
    country_image = models.ImageField(upload_to='country_photo/')

    def __str__(self):
        return self.country_name

class UserProfile(AbstractUser):
    Role_Choices = (
    ('client','client'),
    ('owner','owner'),
    )

    age = models.PositiveSmallIntegerField(validators=[MinValueValidator(18), MaxValueValidator(100)],
                                           null=True, blank=True)
    phone_number = PhoneNumberField()
    user_image = models.ImageField(upload_to='user_image/',null=True,blank=True)
    country = models.ForeignKey(Country, on_delete=models.CASCADE,null=True, blank=True)
    role = models.CharField(max_length=32, choices=Role_Choices,default='client')
    date_register = models.DateField(auto_now_add=True)

    def __str__(self):
        return self.username

class City(models.Model):
    city_name = models.CharField(max_length=50,unique=True)
    city_image = models.ImageField(upload_to='city_photo/')
    country = models.ForeignKey(Country,on_delete=models.CASCADE)

    def __str__(self):
        return self.city_name

class Service(models.Model):
    service_name = models.CharField(max_length=50, unique=True)
    service_image = models.ImageField(upload_to='service_photo/')

    def __str__(self):
        return self.service_name

class Hotel(models.Model):
    hotel_name = models.CharField(max_length=100)
    city =models.ForeignKey(City,on_delete=models.CASCADE,related_name='hotel_city')
    country =models.ForeignKey(Country,on_delete=models.CASCADE)
    hotel_star = models.PositiveSmallIntegerField(choices=[(i, str(i)) for i in range(1,6)],
                                                  null=True,blank=True)
    street = models.CharField(max_length=100)
    postal_index = models.PositiveSmallIntegerField()
    hotel_map = models.URLField(null=True,blank=True)
    service = models.ManyToManyField(Service)
    descriptions = models.TextField()
    owner = models.ForeignKey(UserProfile,on_delete=models.CASCADE)

    def __str__(self):
        return self.hotel_name

    def get_average_rating(self):
        ratings = self.review_hotel.all()
        if ratings.exists():
            return sum(i.rating for i in ratings) / ratings.count()
        return 0

    def get_count_people(self):
        return self.review_hotel.count()

class HotelImage(models.Model):
    hotel = models.ForeignKey(Hotel,on_delete=models.CASCADE,related_name='photo_hotel')
    hotel_image = models.ImageField(upload_to='hotels_photo/')

class Room(models.Model):
    hotel = models.ForeignKey(Hotel,on_delete=models.CASCADE,related_name='room_hotel')
    hotel_room = models.SmallIntegerField(unique=True)
    Type_Choices = (
    ('люкс','люкс'),
    ('полулюкс','полулюкс'),
    ('эконом','эконом'),
    ('семейный','семейный'),
    ('одноместный','одноместный'),
    ('двухместный','двухместный'),
    )
    room_type = models.CharField(choices=Type_Choices,max_length=32)
    Status_Room = (
    ('свободный','свободный'),
    ('забронированный','забронированный'),
    ('занят','занят'),
    )
    room_status = models.CharField(max_length=32,choices=Status_Room)
    price = models.PositiveSmallIntegerField()
    descriptions = models.TextField()
    max_guest = models.PositiveSmallIntegerField()

    def __str__(self):
        return f" номер {self.hotel_room}"


class RoomImage(models.Model):
    room = models.ForeignKey(Room,on_delete=models.CASCADE, related_name='room_photo')
    room_image = models.ImageField(upload_to='rooms_photo/')

class Booking(models.Model):
    hotel = models.ForeignKey(Hotel,on_delete=models.CASCADE)
    room = models.ForeignKey(Room,on_delete=models.CASCADE)
    user = models.ForeignKey(UserProfile,on_delete=models.CASCADE)
    check_in = models.DateField()
    check_out = models.DateField()
    created_date = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.user} — {self.room}"

class Review(models.Model):
    hotel = models.ForeignKey(Hotel,on_delete=models.CASCADE, related_name='review_hotel')
    user = models.ForeignKey(UserProfile,on_delete=models.CASCADE)
    text = models.TextField()
    rating = models.PositiveSmallIntegerField(choices=[(i, str(i)) for i in range(1, 11)],
                                                  null=True, blank=True)
    created_date = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.user} — {self.hotel}"
from rest_framework import serializers
from .models import (UserProfile,Country,City,Hotel,HotelImage,Service,Room,RoomImage,Review,Booking)
from rest_framework_simplejwt.tokens import RefreshToken
from django.contrib.auth import authenticate

class UserRegisterSerializer(serializers.ModelSerializer):
    class Meta:
        model = UserProfile
        fields = ('username', 'email', 'password', 'phone_number')
        extra_kwargs = {'password': {'write_only': True}}

    def create(self, validated_data):
        user = UserProfile.objects.create_user(**validated_data)
        return user

    def to_representation(self, instance):
        refresh = RefreshToken.for_user(instance)
        return {
            'user': {
                'username': instance.username,
                'email': instance.email,
            },
            'access': str(refresh.access_token),
            'refresh': str(refresh),
        }


class LoginSerializer(serializers.Serializer):
    username = serializers.CharField()
    password = serializers.CharField(write_only=True)

    def validate(self, data):
        user = authenticate(**data)
        if user and user.is_active:
            return user
        raise serializers.ValidationError("Неверные учетные данные")

    def to_representation(self, instance):
        refresh = RefreshToken.for_user(instance)
        return {
            'user': {
                'username': instance.username,
                'email': instance.email,
            },
            'access': str(refresh.access_token),
            'refresh': str(refresh),
        }


class CountryNameSerializer(serializers.ModelSerializer):
    class Meta:
        model = Country
        fields = ['country_name']

class CountrySerializer(serializers.ModelSerializer):
    class Meta:
        model = Country
        fields = ['country_name','country_image']

class UserProfileListSerializer(serializers.ModelSerializer):
    class Meta:
        model = UserProfile
        fields = ['first_name','last_name','user_image']

class UserProfileDetailSerializer(serializers.ModelSerializer):
    class Meta:
        model = UserProfile
        fields = '__all__'

class UserProfileNameSerializer(serializers.ModelSerializer):
    country = CountrySerializer()
    class Meta:
        model = UserProfile
        fields = ['first_name','user_image','country']


class CityListSerializer(serializers.ModelSerializer):
    class Meta:
        model = City
        fields = ['id','city_name','city_image']

class CityNameSerializer(serializers.ModelSerializer):
    class Meta:
        model = City
        fields = ['city_name']

class ServiceSerializer(serializers.ModelSerializer):
    class Meta:
        model = Service
        fields = '__all__'

class ServiceNameSerializer(serializers.ModelSerializer):
    class Meta:
        model = Service
        fields = ['service_name','service_image']

class HotelImageSerializer(serializers.ModelSerializer):
    class Meta:
        model = HotelImage
        fields = ['hotel_image']

class HotelSerializer(serializers.ModelSerializer):
    class Meta:
        model = Hotel
        fields = '__all__'

class HotelListSerializer(serializers.ModelSerializer):
    city = CityNameSerializer(read_only=True)
    service = ServiceNameSerializer(many=True)
    photo_hotel = HotelImageSerializer(read_only=True, many=True)
    average_rating = serializers.SerializerMethodField()
    count_people = serializers.SerializerMethodField()
    class Meta:
        model = Hotel
        fields = ['id','hotel_name','hotel_star','city','hotel_map','service','photo_hotel','average_rating','count_people']

    def get_average_rating(self,obj):
        return obj.get_average_rating()

    def get_count_people(self,obj):
        return obj.get_count_people()

class RoomSerializer(serializers.ModelSerializer):
    class Meta:
        model = Room
        fields = '__all__'

class RoomListSerializer(serializers.ModelSerializer):
    class Meta:
        model = Room
        fields = ['id','hotel_room','room_type','price','room_status','max_guest']

class ReviewListSerializer(serializers.ModelSerializer):
    user = UserProfileNameSerializer()
    class Meta:
        model = Review
        fields = ['id','user','text']

class ReviewCreateSerializer(serializers.ModelSerializer):
    class Meta:
        model = Review
        fields = '__all__'

class ReviewDetailSerializer(serializers.ModelSerializer):
    user = UserProfileNameSerializer()
    created_date = serializers.DateTimeField(format='%d-%m-%Y')
    class Meta:
        model = Review
        fields = ['user','text','rating','created_date']

class HotelDetailSerializer(serializers.ModelSerializer):
    city = CityNameSerializer(read_only=True)
    country = CountryNameSerializer(read_only=True)
    service = ServiceNameSerializer(many=True)
    photo_hotel = HotelImageSerializer(read_only=True, many=True)
    room_hotel = RoomListSerializer(read_only=True, many=True)
    review_hotel = ReviewListSerializer(read_only=True, many=True)
    average_rating = serializers.SerializerMethodField()
    count_people = serializers.SerializerMethodField()
    class Meta:
        model = Hotel
        fields = ['hotel_name','street','postal_index','city','country', 'hotel_map','average_rating','count_people',
                  'hotel_star','photo_hotel', 'service','descriptions','room_hotel','review_hotel']

    def get_average_rating(self, obj):
        return obj.get_average_rating()

    def get_count_people(self, obj):
        return obj.get_count_people()

class CityDetailSerializer(serializers.ModelSerializer):
    hotel_city = HotelListSerializer(many=True)
    class Meta:
        model = City
        fields = ['city_name','hotel_city']

class RoomImageSerializer(serializers.ModelSerializer):
    class Meta:
        model = RoomImage
        fields = ['room_image']

class RoomDetailSerializer(serializers.ModelSerializer):
    room_photo = RoomImageSerializer(read_only=True,many=True)
    class Meta:
        model = Room
        fields = ['hotel_room','room_type','price','room_status','max_guest','descriptions','room_photo']

class BookingSerializer(serializers.ModelSerializer):
    hotel = HotelListSerializer(read_only=True)
    room = RoomListSerializer(read_only=True)
    user = UserProfileNameSerializer(read_only=True)
    class Meta:
        model = Booking
        fields = ['id','check_in','check_out','created_date','hotel','room','user']

class BookingCreateSerializer(serializers.ModelSerializer):
    class Meta:
        model = Booking
        fields = '__all__'

    def validate_room(self, room):
        if room.room_status != 'свободный':
            raise serializers.ValidationError('Эта комната уже занята')
        return room
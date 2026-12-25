from django.urls import path,include
from rest_framework import routers
from .views import (UserProfileListAPIView,UserProfileDetailAPIView,CountryViewSet,CityListAPIView,CityDetailAPIView,
                    HotelListAPIView,HotelDetailAPIView,HotelCreateAPIView,HotelEditAPIView,RoomCreateAPIView,
                    RoomEditAPIView,ReviewEditAPIView,RegisterView,LoginView,LogoutView,
                    HotelImageViewSet,ServiceViewSet,RoomListAPIView,RoomDetailAPIView,ReviewListAPIView,
                    ReviewDetailApiView,ReviewCreateAPIView,BookingListAPIView,BookingCreateAPIView,BookingDeleteAPIView)

router = routers.DefaultRouter()


urlpatterns = [
    path('', include(router.urls)),
    path('register/', RegisterView.as_view(), name='user_register'),
    path('login/', LoginView.as_view(), name='user_login'),
    path('logout/', LogoutView.as_view(), name='user_logout'),
    path('users/', UserProfileListAPIView.as_view(), name='users_list'),
    path('users/<int:pk>/', UserProfileDetailAPIView.as_view(), name='users_detail'),
    path('cities/', CityListAPIView.as_view(), name='cities_list'),
    path('cities/<int:pk>/', CityDetailAPIView.as_view(), name='cities_detail'),
    path('hotels/', HotelListAPIView.as_view(), name='hotels_list'),
    path('hotels/<int:pk>/', HotelDetailAPIView.as_view(), name='hotels_detail'),
    path('rooms/', RoomListAPIView.as_view(), name='rooms_list'),
    path('rooms/<int:pk>/', RoomDetailAPIView.as_view(), name='rooms_detail'),
    path('reviews/', ReviewListAPIView.as_view(), name='reviews_list'),
    path('reviews/<int:pk>/', ReviewDetailApiView.as_view(), name='reviews_detail'),
    path('reviews/create/', ReviewCreateAPIView.as_view(), name='reviews_create'),
    path('reviews/<int:pk>/edit/', ReviewEditAPIView.as_view(), name='reviews_edit'),
    path('hotels/create/', HotelCreateAPIView.as_view(), name='hotels_create'),
    path('hotels/<int:pk>/edit/', HotelEditAPIView.as_view(), name='hotels_edit'),
    path('rooms/create/', RoomCreateAPIView.as_view(), name='rooms_create'),
    path('rooms/<int:pk>/edit/', RoomEditAPIView.as_view(), name='rooms_edit'),
    path('booking/', BookingListAPIView.as_view(), name='booking_list'),
    path('booking/create/', BookingCreateAPIView.as_view(), name='booking_create'),
    path('booking/<int:pk>/', BookingDeleteAPIView.as_view(), name='booking_delete'),
]

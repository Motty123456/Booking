from .models import(Country,City,Hotel,Room,Service)
from modeltranslation.translator import TranslationOptions, register

@register(Country)
class CountryTranslationOptions(TranslationOptions):
    fields = ('country_name',)

@register(City)
class CityTranslationOptions(TranslationOptions):
    fields = ('city_name',)

@register(Service)
class ServiceTranslationOptions(TranslationOptions):
    fields = ('service_name',)

@register(Hotel)
class HotelTranslationOptions(TranslationOptions):
    fields = ('hotel_name','street','descriptions')

@register(Room)
class RoomTranslationOptions(TranslationOptions):
    fields = ('descriptions',)


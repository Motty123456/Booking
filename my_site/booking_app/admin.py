from django.contrib import admin
from .models import (UserProfile,Country,City,Hotel,HotelImage,Service,Room,RoomImage,Review,Booking)
from modeltranslation.admin import TranslationAdmin,TranslationInlineModelAdmin


class CityInlane(admin.TabularInline, TranslationInlineModelAdmin):
    model = City
    extra = 1


class HotelImageInlane(admin.TabularInline):
    model = HotelImage
    extra = 1


class RoomImageInlane(admin.TabularInline):
    model = RoomImage
    extra = 1

@admin.register(Country)
class CountryAdmin(TranslationAdmin):
    inlines = [CityInlane]
    class Media:
        js = (
            'http://ajax.googleapis.com/ajax/libs/jquery/1.9.1/jquery.min.js',
            'http://ajax.googleapis.com/ajax/libs/jqueryui/1.10.2/jquery-ui.min.js',
            'modeltranslation/js/tabbed_translation_fields.js',
        )
        css = {
            'screen': ('modeltranslation/css/tabbed_translation_fields.css',),
        }

@admin.register(Hotel)
class HotelAdmin(TranslationAdmin):
    inlines = [HotelImageInlane]
    class Media:
        js = (
            'http://ajax.googleapis.com/ajax/libs/jquery/1.9.1/jquery.min.js',
            'http://ajax.googleapis.com/ajax/libs/jqueryui/1.10.2/jquery-ui.min.js',
            'modeltranslation/js/tabbed_translation_fields.js',
        )
        css = {
            'screen': ('modeltranslation/css/tabbed_translation_fields.css',),
        }

@admin.register(Room)
class RoomAdmin(TranslationAdmin):
    inlines = [RoomImageInlane]
    class Media:
        js = (
            'http://ajax.googleapis.com/ajax/libs/jquery/1.9.1/jquery.min.js',
            'http://ajax.googleapis.com/ajax/libs/jqueryui/1.10.2/jquery-ui.min.js',
            'modeltranslation/js/tabbed_translation_fields.js',
        )
        css = {
            'screen': ('modeltranslation/css/tabbed_translation_fields.css',),
        }

@admin.register(Service)
class ServiceAdmin(TranslationAdmin):
    class Media:
        js = (
            'http://ajax.googleapis.com/ajax/libs/jquery/1.9.1/jquery.min.js',
            'http://ajax.googleapis.com/ajax/libs/jqueryui/1.10.2/jquery-ui.min.js',
            'modeltranslation/js/tabbed_translation_fields.js',
        )
        css = {
            'screen': ('modeltranslation/css/tabbed_translation_fields.css',),
        }

admin.site.register(UserProfile)
admin.site.register(Review)
admin.site.register(Booking)



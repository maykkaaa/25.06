from django.urls import path
from .views import RoomListview, book_room

urlpatterns = [
    path('', RoomListview.as_view(), name='room_list'),
    path('room/<int:room_id>/book/', book_room, name='book_room'),
]